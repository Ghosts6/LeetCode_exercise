#include <stdio.h>

int findCenter(int** edges, int edgesSize, int* edgesColSize) {
    (void)edgesSize;
    (void)edgesColSize;
    if (edges[0][0] == edges[1][0] || edges[0][0] == edges[1][1]) {
        return edges[0][0];
    }
    return edges[0][1];
}

int main() {
    // Example 1: edges = [[1,2],[2,3],[4,2]] -> Output: 2
    int e1_data[3][2] = {{1, 2}, {2, 3}, {4, 2}};
    int* e1[3];
    for (int i = 0; i < 3; i++) e1[i] = e1_data[i];
    int col1 = 2;
    printf("Example 1: %d (expected 2)\n", findCenter(e1, 3, &col1));

    // Example 2: edges = [[1,2],[5,1],[1,3],[1,4]] -> Output: 1
    int e2_data[4][2] = {{1, 2}, {5, 1}, {1, 3}, {1, 4}};
    int* e2[4];
    for (int i = 0; i < 4; i++) e2[i] = e2_data[i];
    int col2 = 2;
    printf("Example 2: %d (expected 1)\n", findCenter(e2, 4, &col2));

    return 0;
}
