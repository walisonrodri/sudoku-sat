print("SUDOKU")
from itertools import combinations
from pysat.solvers import Glucose4

#DEMONSTRACAO DE USO DO SOLVER

formula = Glucose4()
formula.add_clause([1, 2]) # (p v q)
formula.add_clause([-1, 2]) # (~p v q)
formula.add_clause([1, -2]) # (p v ~q)
formula.add_clause([-1, -2]) # (~p v ~q)
print(formula.solve())
print(formula.get_model())

#CRIANDO OS SIMBOLOS PROPOSICIONAIS

mapping_to_int = {}  #MAPEIA CADA SIMBOLO PARA UM INTEIRO
mapping_from_int = {} #MAPEIA DE VOLTA INT -> SIMBOLO
counter_mapping = 1

#nomenclatura das variáveis:
#quadrant: os 9 quadrados mais externos do sudoku
#matrix: posição dos 9 quadrados internos de um quadrante
#value: valor da posicao de um quadrado interno. Vai de 1 até 9

#exemplo: 7_1_2_3_2
#significa que o numero 7 está na posicao 1,2 do quadrante 3,2

for quadrant_i in [1,2,3]:
  for quadrant_j in [1,2,3]:
    for matrix_i in [1,2,3]:
      for matrix_j in [1,2,3]:
        for value in [1,2,3,4,5,6,7,8,9]:
          proposition = f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"
          mapping_to_int[proposition] = counter_mapping
          mapping_from_int[counter_mapping] = proposition
          counter_mapping += 1

#o solver da demonstração já tem cláusulas sobre as variáveis 1 e 2, então o sudoku usa um novo
formula = Glucose4()

#ENTRADA: 0 representa célula vazia
sudoku = [
  [5,3,0,0,7,0,0,0,0],
  [6,0,0,1,9,5,0,0,0],
  [0,9,8,0,0,0,0,6,0],
  [8,0,0,0,6,0,0,0,3],
  [4,0,0,8,0,3,0,0,1],
  [7,0,0,0,2,0,0,0,6],
  [0,6,0,0,0,0,2,8,0],
  [0,0,0,4,1,9,0,0,5],
  [0,0,0,0,8,0,0,7,9],
]

#linha e coluna vão de 1 a 9 no tabuleiro inteiro
def literal(value, row, col):
  quadrant_i, matrix_i = divmod(row - 1, 3)
  quadrant_j, matrix_j = divmod(col - 1, 3)
  return mapping_to_int[f"{value}_{matrix_i+1}_{matrix_j+1}_{quadrant_i+1}_{quadrant_j+1}"]

def exatamente_um(literals):
  formula.add_clause(literals)
  for literal_1, literal_2 in combinations(literals, 2):
    formula.add_clause([-literal_1, -literal_2])

#GARANTE QUE SE CADA QUADRADINHO TIVER UM NUMERO, ELE É O UNICO
for quadrant_i in [1,2,3]:
  for quadrant_j in [1,2,3]:
    for matrix_i in [1,2,3]:
      for matrix_j in [1,2,3]:
        for value in [1,2,3,4,5,6,7,8,9]:
          for different_value in list(range(value+1,10)):
            literal_1 = mapping_to_int[f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"]
            literal_2 = mapping_to_int[f"{different_value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"]
            formula.add_clause([-literal_1, -literal_2])

#GARANTIR QUE CADA QUADRADINHO TEM PELO MENOS UM NUMERO DE 1 A 9
for quadrant_i in [1,2,3]:
  for quadrant_j in [1,2,3]:
    for matrix_i in [1,2,3]:
      for matrix_j in [1,2,3]:
        clause = []
        for value in [1,2,3,4,5,6,7,8,9]:
          proposition = mapping_to_int[f"{value}_{matrix_i}_{matrix_j}_{quadrant_i}_{quadrant_j}"]
          clause.append(proposition)
        formula.add_clause(clause)

#Cada valor aparece uma vez em cada linha, coluna e bloco 3x3
for value in range(1, 10):
  for k in range(1, 10):
    exatamente_um([literal(value, k, col) for col in range(1, 10)])  #linha k
    exatamente_um([literal(value, row, k) for row in range(1, 10)])  #coluna k
  for block_i in range(3):
    for block_j in range(3):
      exatamente_um([literal(value, 3*block_i + i, 3*block_j + j) for i in [1,2,3] for j in [1,2,3]])

#Numeros ja preenchidos no tabuleiro
for i in range(9):
  for j in range(9):
    if sudoku[i][j] != 0:
      formula.add_clause([literal(sudoku[i][j], i+1, j+1)])

#Parte que resolve e monta o tabuleiro.
if formula.solve():
  solucao = [[0]*9 for _ in range(9)]
  for lit in formula.get_model():
    if lit > 0:
      value, matrix_i, matrix_j, quadrant_i, quadrant_j = map(int, mapping_from_int[lit].split("_"))
      solucao[3*(quadrant_i-1) + matrix_i-1][3*(quadrant_j-1) + matrix_j-1] = value

  for i, linha in enumerate(solucao):
    if i in [3, 6]:
      print("------+-------+------")
    print(" | ".join(" ".join(map(str, linha[k:k+3])) for k in [0, 3, 6]))
else:
  print("O sudoku não tem solução.")