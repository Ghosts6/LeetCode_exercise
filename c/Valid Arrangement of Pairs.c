#include <stdio.h>
#include <stdlib.h>

/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */

// Eulerian path (Hierholzer, iterative) over compressed node ids: O(E log E) time, O(E) space.
static int cmpInt(const void* a, const void* b) {
    int x = *(const int*)a, y = *(const int*)b;
    return (x > y) - (x < y);
}

static int indexOf(const int* sorted, int n, int value) {
    int lo = 0, hi = n - 1;
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (sorted[mid] < value) lo = mid + 1;
        else hi = mid;
    }
    return lo;
}

int** validArrangement(int** pairs, int pairsSize, int* pairsColSize, int* returnSize, int** returnColumnSizes) {
    (void)pairsColSize;
    int m = pairsSize;

    // compress node values (up to 1e9) to 0..n-1
    int* nodes = malloc(2 * m * sizeof(int));
    for (int i = 0; i < m; i++) {
        nodes[2 * i] = pairs[i][0];
        nodes[2 * i + 1] = pairs[i][1];
    }
    qsort(nodes, 2 * m, sizeof(int), cmpInt);
    int n = 0;
    for (int i = 0; i < 2 * m; i++) {
        if (i == 0 || nodes[i] != nodes[i - 1]) nodes[n++] = nodes[i];
    }

    // adjacency as linked lists of edge ids; balance = out - in
    int* head = malloc(n * sizeof(int));
    int* balance = calloc(n, sizeof(int));
    int* next = malloc(m * sizeof(int));
    int* to = malloc(m * sizeof(int));
    for (int i = 0; i < n; i++) head[i] = -1;
    for (int e = 0; e < m; e++) {
        int u = indexOf(nodes, n, pairs[e][0]);
        int v = indexOf(nodes, n, pairs[e][1]);
        to[e] = v;
        next[e] = head[u];
        head[u] = e;
        balance[u]++;
        balance[v]--;
    }

    // start at the node with one extra outgoing edge, else anywhere (circuit)
    int start = indexOf(nodes, n, pairs[0][0]);
    for (int i = 0; i < n; i++) {
        if (balance[i] == 1) {
            start = i;
            break;
        }
    }

    // stack holds (node, edge used to reach it); depth is at most m + 1
    int* stackNode = malloc((m + 1) * sizeof(int));
    int* stackEdge = malloc((m + 1) * sizeof(int));
    int* order = malloc(m * sizeof(int));
    int top = 0, count = 0;
    stackNode[top] = start;
    stackEdge[top++] = -1;
    while (top > 0) {
        int u = stackNode[top - 1];
        if (head[u] != -1) {
            int e = head[u];
            head[u] = next[e];
            stackNode[top] = to[e];
            stackEdge[top++] = e;
        } else {
            int e = stackEdge[--top];
            if (e != -1) order[count++] = e;  // edges come out in reverse path order
        }
    }

    *returnSize = m;
    *returnColumnSizes = malloc(m * sizeof(int));
    int** result = malloc(m * sizeof(int*));
    for (int i = 0; i < m; i++) {
        int e = order[m - 1 - i];
        result[i] = malloc(2 * sizeof(int));
        result[i][0] = pairs[e][0];
        result[i][1] = pairs[e][1];
        (*returnColumnSizes)[i] = 2;
    }

    free(nodes);
    free(head);
    free(balance);
    free(next);
    free(to);
    free(stackNode);
    free(stackEdge);
    free(order);
    return result;
}

static void printResult(int** res, int size) {
    printf("[");
    for (int i = 0; i < size; i++) printf(i ? ",[%d,%d]" : "[%d,%d]", res[i][0], res[i][1]);
    printf("]\n");
}

static void freeResult(int** res, int size, int* colSizes) {
    for (int i = 0; i < size; i++) free(res[i]);
    free(res);
    free(colSizes);
}

// Test cases

int main(void) {
    int returnSize, *returnColumnSizes;

    // case 1
    int pairs1[][2] = {{5, 1}, {4, 5}, {11, 9}, {9, 4}};
    int* rows1[] = {pairs1[0], pairs1[1], pairs1[2], pairs1[3]};
    int colSizes1[] = {2, 2, 2, 2};
    int** r1 = validArrangement(rows1, 4, colSizes1, &returnSize, &returnColumnSizes);
    printf("Result of test case 1 : ");
    printResult(r1, returnSize);
    freeResult(r1, returnSize, returnColumnSizes);

    // case 2
    int pairs2[][2] = {{1, 3}, {3, 2}, {2, 1}};
    int* rows2[] = {pairs2[0], pairs2[1], pairs2[2]};
    int colSizes2[] = {2, 2, 2};
    int** r2 = validArrangement(rows2, 3, colSizes2, &returnSize, &returnColumnSizes);
    printf("Result of test case 2 : ");
    printResult(r2, returnSize);
    freeResult(r2, returnSize, returnColumnSizes);

    // case 3
    int pairs3[][2] = {{1, 2}, {1, 3}, {2, 1}};
    int* rows3[] = {pairs3[0], pairs3[1], pairs3[2]};
    int colSizes3[] = {2, 2, 2};
    int** r3 = validArrangement(rows3, 3, colSizes3, &returnSize, &returnColumnSizes);
    printf("Result of test case 3 : ");
    printResult(r3, returnSize);
    freeResult(r3, returnSize, returnColumnSizes);

    return 0;
}
