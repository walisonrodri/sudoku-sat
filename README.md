# Sudoku com SAT

Atividade de Lógica para Computação (Prof. Alexandre Arruda). Solver de Sudoku que modela o problema como uma fórmula proposicional em FNC e resolve com o SAT solver Glucose4, da biblioteca `python-sat`.

**Equipe:** *Walison Barbosa Rodrigues - 556454*  
**Vídeo de apresentação:** *https://drive.google.com/file/d/1dHTlzcz5FT27iJcljbTkO5IzrGfNF_vZ/view?usp=sharing*

## Como executar

Instale a dependência:

```bash
pip install python-sat
```

Execute o programa:

```bash
python main.py
```

Para resolver outro Sudoku, altere a matriz `sudoku` no arquivo. Células vazias são representadas por `0`.

## Modelagem

Cada proposição `v_i_j_qi_qj` significa "o número `v` está na posição `(i, j)` do quadrante `(qi, qj)". São 9 × 9 × 9 = 729 variáveis, mapeadas para inteiros de 1 a 729, que é o formato exigido pelo solver.

As regras do Sudoku viram cláusulas:

| Regra | Cláusulas |
|---|---|
| Cada célula tem exatamente um número | Uma cláusula com os 9 valores possíveis (pelo menos um) e uma cláusula `(¬a ∨ ¬b)` para cada par de valores (no máximo um) |
| Cada número aparece uma vez em cada linha | Para cada número e linha: pelo menos uma célula e nenhum par de células com o número |
| Cada número aparece uma vez em cada coluna | O mesmo, por coluna |
| Cada número aparece uma vez em cada bloco 3×3 | O mesmo, por bloco |
| Números já preenchidos | Uma cláusula unitária para cada célula preenchida |

Cada uma das quatro primeiras regras gera 2.997 cláusulas. Com as 30 cláusulas unitárias do Sudoku de exemplo, a fórmula tem 12.018 cláusulas.

## Resultado

Se a fórmula é satisfatível, o modelo devolvido pelo solver é decodificado: cada literal positivo indica o valor de uma célula, e o tabuleiro é impresso. Se não é satisfatível, o programa informa que o Sudoku não tem solução.

O código também apresenta uma demonstração inicial do funcionamento do solver, utilizando uma fórmula propositalmente insatisfatível. Por isso, os resultados `False` e `None` aparecem antes da resolução do Sudoku.

Saída para o Sudoku do enunciado:

```text
SUDOKU
False
None
5 3 4 | 6 7 8 | 9 1 2
6 7 2 | 1 9 5 | 3 4 8
1 9 8 | 3 4 2 | 5 6 7
------+-------+------
8 5 9 | 7 6 1 | 4 2 3
4 2 6 | 8 5 3 | 7 9 1
7 1 3 | 9 2 4 | 8 5 6
------+-------+------
9 6 1 | 5 3 7 | 2 8 4
2 8 7 | 4 1 9 | 6 3 5
3 4 5 | 2 8 6 | 1 7 9
```

## Arquivos

- `main.py`: modelagem e resolução do Sudoku.
- `README.md`: documentação do projeto.
- `requirements.txt`: dependência necessária para executar o programa.