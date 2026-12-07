void sortArray(int nums[], int size) {
    for (int pass = 0; pass < size - 1; pass++) {
        bool swapped = false;
        for (int k = 0; k < size - pass - 1; k++) {
            if (nums[k] > nums[k + 1]) {
                int temp = nums[k];
                nums[k] = nums[k + 1];
                nums[k + 1] = temp;
                swapped = true;
            }
        }
        if (!swapped) break;
    }
}
