MOD = 998244353

def solve():
    A, B, C = map(int, input().split())
    
    inv2 = pow(2, MOD - 2, MOD)
    
   
    def gauss(n):
        return (n % MOD) * ((n + 1) % MOD) % MOD * inv2 % MOD
    
    resultado = gauss(A) * gauss(B) % MOD * gauss(C) % MOD
    print(resultado)

solve()