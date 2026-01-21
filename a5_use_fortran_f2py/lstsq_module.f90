subroutine solve_lstsq(A, b, x, m, n)
    ! Solve least squares problem: minimize ||Ax - b||
    ! A: m x n matrix (input)
    ! b: m-vector (input)
    ! x: n-vector (output) - solution
    ! m: number of rows
    ! n: number of columns

    implicit none
    integer, parameter :: dp = kind(1.0d0)
    integer, intent(in) :: m, n
    real(dp), intent(in) :: A(m, n)
    real(dp), intent(in) :: b(m)
    real(dp), intent(out) :: x(n)

    ! Local variables
    integer :: nrhs, lda, ldb, info, lwork
    real(dp), allocatable :: A_work(:,:), b_work(:), work(:)

    ! Set parameters
    nrhs = 1
    lda = m
    ldb = max(m, n)

    ! Allocate working arrays (DGELS modifies input arrays)
    allocate(A_work(m, n))
    allocate(b_work(ldb))

    ! Copy input data to working arrays
    A_work = A
    b_work(1:m) = b
    if (ldb > m) then
        b_work(m+1:ldb) = 0.0_dp
    end if

    ! Workspace query
    lwork = -1
    allocate(work(1))
    call dgels('N', m, n, nrhs, A_work, lda, b_work, ldb, work, lwork, info)

    lwork = int(work(1))
    deallocate(work)
    allocate(work(lwork))

    ! Solve least squares problem
    call dgels('N', m, n, nrhs, A_work, lda, b_work, ldb, work, lwork, info)

    if (info /= 0) then
        print *, "DGELS failed with INFO =", info
        x = 0.0_dp
        return
    end if

    ! Extract solution (stored in first n elements of b_work)
    x = b_work(1:n)

    ! Clean up
    deallocate(A_work, b_work, work)

end subroutine solve_lstsq
