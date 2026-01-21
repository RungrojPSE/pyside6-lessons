# Pyside Template

## Build the application

```bash
pyinstaller --noconfirm app.spec

# clean up
./clean
```

## Add Logo, Images

Add the assets in `assets` then convert into binary of python otherwise you have to set content into `app.spec` while compile into application

```sh
pyside6-rcc resources/resources.qrc -o resources/resources.py
```

## Getting Started

In order to make the files can be run separately, and also can integration
the files is created as

1. create folder structure
2. create data entities
3. create data repository
4. create view
5. create model
6. create controller

## Create resource

3. Create repository

```sh

# Run views
python -m views.qmdisubwindow_compounds
python -m views.qmdisubwindow_properties
python -m views.qmainwindow_main

# Run App
python main.py
```


.gitignore         # Specifies files/folders to ignore in git version control
app.spec           # Build or packaging specification (often for PyInstaller)
config.py          # Application configuration settings
main.py            # Main entry point of the application
README.md          # Project overview and documentation
requirements.txt   # Python dependencies list
settings.json      # Additional configuration in JSON format
watcher.py         # Likely a file watcher or auto-reloader script
_docs/             # Project documentation files
_examples/         # Example scripts or usage demos
_outputs/          # Generated output files (e.g., reports, exports)
assets/            # Static files (images, icons, etc.)
build/             # Build artifacts or distribution files
controllers/       # Application logic/controllers (MVC pattern)
entities/          # Core objects or data entities
models/            # Data processing, modeling calulating
repositories/      # Data access layer (database/file repositories)
utils/             # Utility/helper functions and modules
views/             # UI components or templates (MVC pattern)



