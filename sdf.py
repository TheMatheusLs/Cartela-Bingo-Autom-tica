import random
import os
import time

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def sortear_pedras():
    pedras = list(range(1, 76))
    random.shuffle(pedras)
    sorteados = []
    
    # Apelidos clássicos do Bingo (opcional)
    apelidos = {
        1: "Começou o jogo!", 22: "Dois patinhos na lagoa", 
        33: "Idade de Cristo", 45: "Fim do primeiro tempo",
        13: "Galo!", 51: "Uma boa ideia", 75: "Terminou!"
    }

    limpar_tela()
    print("🎄 --- BINGO DA FAMÍLIA: SORTEADOR --- 🎄")
    print("Pressione [ENTER] para sortear a próxima pedra.")
    input()

    while pedras:
        atual = pedras.pop(0)
        sorteados.append(atual)
        sorteados.sort()
        
        limpar_tela()
        print("\n" + "="*40)
        print(f"   ÚLTIMA PEDRA:  >>  {atual:02d}  <<")
        print("="*40)
        
        if atual in apelidos:
            print(f"✨ {apelidos[atual]} ✨\n")
        else:
            print("\n")

        print(f"Total sorteados: {len(sorteados)}/75")
        print("-" * 40)
        print("Histórico (Ordem Numérica):")
        # Mostra o histórico bonitinho
        lista_str = [f"{n:02d}" for n in sorteados]
        print(", ".join(lista_str))
        print("-" * 40)
        
        try:
            input("\n[ENTER] Próxima pedra...")
        except KeyboardInterrupt:
            print("\nJogo encerrado!")
            break
            
    print("\nFIM DAS PEDRAS! ALGUÉM TEM QUE TER GANHO!")

if __name__ == "__main__":
    sortear_pedras()