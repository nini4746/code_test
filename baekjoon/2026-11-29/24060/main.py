import sys

'''
a = 배열
p = 시작
q = (p + r) / 2
r = 끝  
'''
count = 0     # 지금까지 저장한 횟수
answer = -1   # K번째로 저장한 값 (K번째가 없으면 -1 그대로)

def merge_sort(a, p, r):
    if (p < r):
        q =(p + r) // 2
        merge_sort(a, p, q)
        merge_sort(a, q + 1, r)
        merge(a,p,q,r)
    return a

def merge(a, p, q, r):
    global count, answer
    i = p
    j = q + 1
    tmp = []
    while (i <= q and j <= r):
        if (a[i] <= a[j]):
            s = a[i]
            tmp.append(s)
            i += 1
        else:
            s = a[j]
            tmp.append(s)
            j += 1
    while (i <= q):
        tmp.append(a[i])
        i += 1
    while (j <= r):
        tmp.append(a[j])
        j += 1
    i = p
    t = 0
    while (i <= r):
        a[i] = tmp[t]
        count += 1
        if count == k:
            answer = a[i]
        i += 1
        t += 1
    return a

input = sys.stdin.readline
sys.setrecursionlimit(10**6)

n, k = map(int, input().split())
a = list(map(int, input().split()))

merge_sort(a, 0, n - 1)

print(answer)

"""

merge_sort(A[p..r]) { # A[p..r]을 오름차순 정렬한다.
    if (p < r) then {
        q <- ⌊(p + r) / 2⌋;       # q는 p, r의 중간 지점
        merge_sort(A, p, q);      # 전반부 정렬
        merge_sort(A, q + 1, r);  # 후반부 정렬
        merge(A, p, q, r);        # 병합
    }
}

# A[p..q]와 A[q+1..r]을 병합하여 A[p..r]을 오름차순 정렬된 상태로 만든다.
# A[p..q]와 A[q+1..r]은 이미 오름차순으로 정렬되어 있다.
merge(A[], p, q, r) {
    i <- p; j <- q + 1; t <- 1;
    while (i ≤ q and j ≤ r) {
        if (A[i] ≤ A[j])
        then tmp[t++] <- A[i++]; # tmp[t] <- A[i]; t++; i++;
        else tmp[t++] <- A[j++]; # tmp[t] <- A[j]; t++; j++;
    }
    while (i ≤ q)  # 왼쪽 배열 부분이 남은 경우
        tmp[t++] <- A[i++];
    while (j ≤ r)  # 오른쪽 배열 부분이 남은 경우
        tmp[t++] <- A[j++];
    i <- p; t <- 1;
    while (i ≤ r)  # 결과를 A[p..r]에 저장
        A[i++] <- tmp[t++]; 
}

"""
