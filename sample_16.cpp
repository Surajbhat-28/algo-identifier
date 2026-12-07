void mergeParts(int arr[], int l, int m, int r) {
    int total = r - l + 1;
    int* tmp = new int[total];
    int i = l, j = m + 1, k = 0;
    while (i <= m && j <= r) {
        tmp[k++] = (arr[i] <= arr[j]) ? arr[i++] : arr[j++];
    }
    while (i <= m) tmp[k++] = arr[i++];
    while (j <= r) tmp[k++] = arr[j++];
    for (int idx = 0; idx < total; ++idx) arr[l + idx] = tmp[idx];
    delete[] tmp;
}

void sortArr(int arr[], int l, int r) {
    if (l < r) {
        int mid = l + (r - l) / 2;
        sortArr(arr, l, mid);
        sortArr(arr, mid + 1, r);
        mergeParts(arr, l, mid, r);
    }
}
