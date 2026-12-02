# Map each output frame (timed to the new voice) to a source frame of the example story (timed to the original voice).
import json
A = [(0,0),(2.61,2.54),(2.95,2.62),(4.22,3.82),(5.01,5.00),(7.03,6.67),(7.50,7.89),(8.91,8.79),(9.29,9.59),
     (11.40,11.30),(11.79,11.43),(13.62,13.10),(14.22,14.07),(15.53,14.90),(16.10,15.84),(16.54,16.32),(16.74,16.58),(19.39,18.78),(19.72,19.17)]
N = round(19.174 * 30)
out = []
for i in range(N):
    t = i / 30
    for (o0, n0), (o1, n1) in zip(A, A[1:]):
        if n0 <= t <= n1 or (o1, n1) == A[-1]:
            src = o0 + (o1 - o0) * min(1, (t - n0) / (n1 - n0)); break
    out.append(round(min(591, src * 30), 3))
json.dump(out, open('work/warp.json', 'w')); print(N, out[:5], out[-3:])
