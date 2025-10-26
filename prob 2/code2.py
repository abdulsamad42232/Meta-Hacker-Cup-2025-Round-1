def Solve():
    with open("input.txt", "r") as f:
        data = f.read().strip().split()
        T = int(data[0])
        index = 1
        results = []

        for case in range(1, T + 1):
            N = int(data[index])
            index += 1
            heights = [int(data[index + i]) for i in range(N)]
            index += N

            # Include the ground
            current = 0
            required = 0

            # Step 1: Find initial ladder size (max difference)
            for h in heights:
                required = max(required, abs(h - current))
                current = h

            # Step 2: Simulate climbing with that ladder size
            current_height = 0
            ladder = required
            for h in heights:
                diff = abs(h - current_height)
                if diff == ladder:
                    ladder -= 1  # reduce ladder height by 1
                elif diff > ladder:
                    required += 1
                    ladder = required - 1
                current_height = h

            results.append(f"Case #{case}: {required}")

    with open("output.txt", "w") as f:
        f.write("\n".join(results))


if __name__ == "__main__":
    Solve()
