# binder.py
from __future__ import annotations

import sys
from enum import Enum
from typing import Any, Callable, Dict, TypeVar, get_origin, get_args

from PySide6.QtCore import QObject, Signal, Slot, QEvent
from PySide6.QtWidgets import (
    QWidget, QLineEdit, QSpinBox, QDoubleSpinBox, QCheckBox,
    QComboBox, QTextEdit, QApplication
)
from pydantic import BaseModel, ValidationError


T = TypeVar("T", bound=BaseModel)


class ModelBinder(QObject):
    """
    Connects a Pydantic model instance to a collection of Qt widgets.
    """

    # ------------------------------------------------------------------ #
    # Construction
    # ------------------------------------------------------------------ #
    def __init__(self, model: T, parent: QObject | None = None):
        super().__init__(parent)
        self._model: T = model
        self._connections: list[tuple[QObject, Signal, Callable]] = []

    # ------------------------------------------------------------------ #
    # Public API
    # ------------------------------------------------------------------ #
    def bind(self, field: str, widget: QWidget, *, two_way: bool = True) -> None:
        """
        Bind *field* of the model to *widget*.

        ``two_way=True`` creates both directions:
            model → widget   (on model change)
            widget → model   (on user edit + validation)
        """
        if not hasattr(self._model, field):
            raise AttributeError(f"Model has no field '{field}'")

        # 1. model → widget (always)
        self._connect_model_to_widget(field, widget)

        # 2. widget → model (optional)
        if two_way:
            self._connect_widget_to_model(field, widget)

    # ------------------------------------------------------------------ #
    # Internal helpers
    # ------------------------------------------------------------------ #
    def _connect_model_to_widget(self, field: str, widget: QWidget) -> None:
        """Push current model value into the widget and watch for future changes."""
        # push once
        self._push_value(field, widget)

        # watch model changes – we monkey-patch a tiny signal onto the model
        signal_name = f"__{field}_changed"
        if not hasattr(self._model, signal_name):
            setattr(self._model, signal_name, Signal())

        signal: Signal = getattr(self._model, signal_name)
        signal.connect(lambda: self._push_value(field, widget))
        self._connections.append((self._model, signal, lambda: self._push_value(field, widget)))

    def _connect_widget_to_model(self, field: str, widget: QWidget) -> None:
        """Pull widget value into the model (with validation)."""
        handler = self._make_widget_handler(field, widget)
        if isinstance(widget, QLineEdit):
            widget.textChanged.connect(handler)
        elif isinstance(widget, (QSpinBox, QDoubleSpinBox)):
            widget.valueChanged.connect(handler)
        elif isinstance(widget, QCheckBox):
            widget.stateChanged.connect(handler)
        elif isinstance(widget, QComboBox):
            widget.currentIndexChanged.connect(handler)
        elif isinstance(widget, QTextEdit):
            widget.textChanged.connect(handler)
        else:
            raise TypeError(f"Unsupported widget type {type(widget)!r}")

        self._connections.append((widget, None, handler))

    # ------------------------------------------------------------------ #
    # Value conversion helpers
    # ------------------------------------------------------------------ #
    def _push_value(self, field: str, widget: QWidget) -> None:
        """model → widget"""
        value = getattr(self._model, field)
        setter = self._widget_setter(widget)
        setter(value)

    def _pull_value(self, field: str, widget: QWidget) -> Any:
        """widget → raw python value"""
        getter = self._widget_getter(widget)
        return getter()

    # ------------------------------------------------------------------ #
    # Widget → model handler factory
    # ------------------------------------------------------------------ #
    def _make_widget_handler(self, field: str, widget: QWidget) -> Callable[[Any], None]:
        """Return a slot that validates & updates the model."""
        field_type = self._model.__annotations__[field]

        @Slot(object)
        def handler(raw):
            try:
                # Convert raw Qt value to the type expected by Pydantic
                py_val = self._coerce(raw, field_type)

                # Build a temporary dict and let Pydantic validate
                tmp = {field: py_val}
                updated = self._model.model_copy(update=tmp)
                self._model = updated  # replace reference (triggers signals)

                # Emit our custom signal so other bindings refresh
                signal = getattr(self._model, f"__{field}_changed")
                signal.emit()

            except ValidationError as exc:
                # Optionally highlight the widget
                widget.setStyleSheet("border: 2px solid red;")
                print(f"Validation error for {field}: {exc}")
            except Exception as exc:
                widget.setStyleSheet("border: 2px solid orange;")
                print(f"Unexpected error: {exc}")
            else:
                widget.setStyleSheet("")  # clear error style

        return handler

    # ------------------------------------------------------------------ #
    # Coercion / type mapping
    # ------------------------------------------------------------------ #
    def _coerce(self, raw: Any, target_type) -> Any:
        """Convert Qt raw value → Python value that matches target_type."""
        origin = get_origin(target_type)
        args = get_args(target_type)

        # ---- primitives ------------------------------------------------
        if target_type is str:
            return str(raw)
        if target_type is int:
            return int(raw)
        if target_type is float:
            return float(raw)
        if target_type is bool:
            return bool(raw)

        # ---- Enum -------------------------------------------------------
        if issubclass_safe(target_type, Enum):
            if isinstance(raw, int):          # QComboBox index → enum value
                return list(target_type)[raw]
            return target_type(raw)

        # ---- Optional ---------------------------------------------------
        if origin is None and args:  # Optional[T] → Union[T, None]
            if raw in ("", None):
                return None
            return self._coerce(raw, args[0])

        # ---- List / Dict (JSON strings) ---------------------------------
        if origin in (list, dict):
            import json
            try:
                return json.loads(str(raw))
            except json.JSONDecodeError:
                raise ValueError("Expected JSON string for list/dict")

        raise TypeError(f"Cannot coerce to {target_type}")

    # ------------------------------------------------------------------ #
    # Widget getter / setter tables
    # ------------------------------------------------------------------ #
    def _widget_getter(self, w: QWidget) -> Callable[[], Any]:
        if isinstance(w, QLineEdit):
            return w.text
        if isinstance(w, QSpinBox):
            return w.value
        if isinstance(w, QDoubleSpinBox):
            return w.value
        if isinstance(w, QCheckBox):
            return w.isChecked
        if isinstance(w, QComboBox):
            return w.currentIndex
        if isinstance(w, QTextEdit):
            return w.toPlainText
        raise TypeError(f"No getter for {type(w)}")

    def _widget_setter(self, w: QWidget) -> Callable[[Any], None]:
        if isinstance(w, QLineEdit):
            return lambda v: w.setText(str(v) if v is not None else "")
        if isinstance(w, (QSpinBox, QDoubleSpinBox)):
            return lambda v: w.setValue(v if v is not None else 0)
        if isinstance(w, QCheckBox):
            return lambda v: w.setChecked(bool(v))
        if isinstance(w, QComboBox):
            # expects an Enum → set index
            return lambda v: w.setCurrentIndex(list(w.property("enum_type"))[v]
                                            if isinstance(v, Enum) else w.findText(str(v)))
        if isinstance(w, QTextEdit):
            return lambda v: w.setPlainText(str(v) if v is not None else "")
        raise TypeError(f"No setter for {type(w)}")

    # ------------------------------------------------------------------ #
    # Cleanup
    # ------------------------------------------------------------------ #
    def disconnect_all(self):
        for obj, signal, slot in self._connections:
            if signal:
                signal.disconnect(slot)
        self._connections.clear()


def issubclass_safe(cls, base):
    try:
        return issubclass(cls, base)
    except TypeError:
        return False