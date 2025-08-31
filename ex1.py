n = int(input())
jogadores = []
MaiorNumGols = -1
for i in range (n):
    jogador = {}
    
    jogador["nome"] = input()
    jogador["time"] = input()
    jogador["posição"] = input()
    jogador["numGols"] = int(input())
    jogadores.append(jogador)
    
    if(jogador["numGols"] > MaiorNumGols):
        goleador = jogador["nome"]
        MaiorNumGols = jogador["numGols"]
    
print(goleador)

    
     