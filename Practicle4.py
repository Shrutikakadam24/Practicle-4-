def best_subarray_with_constraint(arr, constraint):
    n = len(arr)
    if n == 0:
        return None, None

    best_sum = float('-inf')
    best_subarray = []


    left = 0
    current_sum = 0
    for right in range(n):
        current_sum += arr[right]


        while current_sum > constraint and left <= right:
            current_sum -= arr[left]
            left += 1

        if current_sum <= constraint and current_sum > best_sum:
            best_sum = current_sum
            best_subarray = arr[left:right + 1]

    if best_sum == float('-inf'):
        return None, None
    return best_sum, best_subarray

test_cases = [
    # 1. Basic small array
    ([2, 1, 3, 4], 5),

    # 2. Exact match
    ([2, 2, 2, 2], 4),

    # 3. Single element equals constraint
    ([1, 5, 2, 3], 5),

    # 4. All elements bigger than constraint
    ([6, 7, 8], 5),

    # 5. Multiple optimal subarrays
    ([1, 2, 3, 2, 1], 5),

    # 6. Large window valid
    ([1, 1, 1, 1, 1], 4),

    # 7. Sliding window shrink needed
    ([4, 2, 3, 1], 5),

    # 8. Empty array
    ([], 10),

    # 9. Constraint = 0
    ([1, 2, 3], 0),

    # 10. Very large input (stress test)
    (list(range(1, 100001)), 10**9)
]



# Run test cases

for idx, (arr, constraint) in enumerate(test_cases, 1):
    best_sum, subarray = best_subarray_with_constraint(arr, constraint)
    print(f"Test {idx}: array length={len(arr)}, constraint={constraint}")
    if subarray is None:
        print("  ➤ No feasible subarray\n")
    else:
        print(f"  ➤ Array : {arr},Best subarray: {subarray}, sum = {best_sum}\n")
