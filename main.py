from collections import deque
from pathlib import Path
import sys


def solve(data: bytes) -> bytes:
    tokens = data.split()
    if not tokens:
        return b""

    it = iter(tokens)
    t = int(next(it))
    answers = []

    for _ in range(t):
        rows = int(next(it))
        cols = int(next(it))
        stride = cols + 2
        grid = bytearray(b"#") * ((rows + 2) * stride)
        start = end = -1

        for r in range(rows):
            line = next(it)
            base = (r + 1) * stride + 1
            grid[base:base + cols] = line
            s_pos = line.find(b"S")
            e_pos = line.find(b"E")
            if s_pos >= 0:
                start = base + s_pos
            if e_pos >= 0:
                end = base + e_pos

        if start < 0 or end < 0:
            answers.append("-1")
            continue

        size = (rows + 2) * stride
        distance_start = bytearray(size)
        distance_end = bytearray(size)
        distance_start[start] = 1
        distance_end[end] = 1
        queue_start = deque([start])
        queue_end = deque([end])
        result = -1

        while queue_start and queue_end:
            if len(queue_start) <= len(queue_end):
                queue = queue_start
                own_distance = distance_start
                other_distance = distance_end
            else:
                queue = queue_end
                own_distance = distance_end
                other_distance = distance_start

            pos = queue.popleft()
            next_distance = own_distance[pos] + 1
            for neighbor in (pos - 1, pos + 1, pos - stride, pos + stride):
                if grid[neighbor] != 35:
                    if other_distance[neighbor]:
                        result = own_distance[pos] + other_distance[neighbor] - 1
                        break
                    if own_distance[neighbor] == 0:
                        own_distance[neighbor] = next_distance
                        queue.append(neighbor)
            if result >= 0:
                break

        answers.append(str(result))

    return ("\n".join(answers) + "\n").encode()


def main() -> None:
    input_dir = Path("/input")
    files = sorted(input_dir.glob("*.in")) if input_dir.is_dir() else []
    if files:
        source = files[0]
        data = source.read_bytes()
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / (source.stem + ".out")).write_bytes(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
