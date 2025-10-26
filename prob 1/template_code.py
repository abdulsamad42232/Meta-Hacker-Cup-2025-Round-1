def Solve():
    with open("input.txt", "r") as f:
        data = f.read().strip().split()
        
        Test_cases=int(data[0])
        index=1
        results=[]

        for case in range(1,Test_cases+1):
            N=int(data[index])
            index +=1
            K=int(data[index])
            index +=1
            Times=[]
            for timing in range(N):
                Times.append(int(data[index]))
                index +=1
                min_time=min(Times)
                
                if N==1:
                    total_time=(min_time)
                else:
                    total_time=(2*N-3)*min_time
            if total_time <=K:
                ans="YES"
            else:
                ans="NO"

            results.append(f"Case #{case}: {ans}")

            with open("output.txt","w") as f:
                f.write("\n".join(results))



if __name__=="__main__":
    Solve()