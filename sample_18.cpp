void ptrSort(int* begin, int n) {
    for (int i = 0; i < n - 1; ++i) {
        for (int j = 0; j < n - i - 1; ++j) {
            if (*(begin + j) > *(begin + j + 1)) {
                int tmp = *(begin + j);
                *(begin + j) = *(begin + j + 1);
                *(begin + j + 1) = tmp;
            }
        }
    }
}
