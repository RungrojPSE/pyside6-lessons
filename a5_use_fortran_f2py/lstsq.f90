program lstsq_example
    implicit none
    integer, parameter :: dp = kind(1.0d0)
    integer :: m, n, nrhs, lda, ldb, info, lwork
    real(dp), allocatable :: A(:,:), b(:), work(:)

    ! Dimensions
    m = 4
    n = 2
    nrhs = 1
    lda = m
    ldb = max(m, n)

    allocate(A(m,n), b(ldb))

    ! Matrix A
    A = reshape([ &
        1.0_dp, 1.0_dp, &
        1.0_dp, 2.0_dp, &
        1.0_dp, 3.0_dp, &
        1.0_dp, 4.0_dp ], shape(A))

    ! Right-hand side b
    b(1:4) = [6.0_dp, 5.0_dp, 7.0_dp, 10.0_dp]

    ! Workspace query
    lwork = -1
    allocate(work(1))
    call dgels('N', m, n, nrhs, A, lda, b, ldb, work, lwork, info)

    lwork = int(work(1))
    deallocate(work)
    allocate(work(lwork))

    ! Solve least squares
    call dgels('N', m, n, nrhs, A, lda, b, ldb, work, lwork, info)

    if (info /= 0) then
        print *, "DGELS failed with INFO =", info
        stop
    end if

    ! Solution x is stored in b(1:n)
    print *, "Least squares solution x:"
    print *, b(1:n)

end program lstsq_example
