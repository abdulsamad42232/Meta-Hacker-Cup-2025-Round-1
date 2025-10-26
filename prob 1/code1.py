def Solve():
    with open("input.txt", "r") as f:
        data = f.read().strip().split()
        Test_cases=int(data[0])
        index=1
        maximux_height=0
        results=[]
        for case in range(1,Test_cases+1):
            N=int(data[index])
            index +=1
            heights=[]
            differences=[]
            for height in range(N):
                heights.append(int(data[index]))
                index +=1
            if len(heights)==1:
                maximux_height=0
            else:
                for i in range(N-1):
                    differences.append(abs(heights[i]-heights[i+1]))
                maximux_height=max(differences) 
            results.append(f"Case #{case}: {maximux_height}")

            with open("output.txt","w") as f:
                f.write("\n".join(results))

if __name__=="__main__":
    Solve()