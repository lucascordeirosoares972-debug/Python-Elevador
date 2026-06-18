# 🛗 Sistema Inteligente de Elevadores

Projeto desenvolvido para a disciplina de **Lógica de Programação com Python**, com o objetivo de simular o funcionamento de dois elevadores em um prédio universitário, aplicando conceitos fundamentais de programação como funções, estruturas condicionais, laços de repetição, listas e validação de dados.

---

## 🎯 Objetivo

Desenvolver um sistema capaz de:

* Receber chamadas de usuários em diferentes andares;
* Validar andares de origem e destino;
* Identificar o elevador mais próximo do usuário;
* Simular a movimentação dos elevadores;
* Atualizar a posição dos elevadores após cada viagem;
* Registrar e exibir o histórico de chamadas realizadas.

---

## 🏢 Estrutura do Prédio

O sistema considera os seguintes andares:

| Código | Local     |
| ------ | --------- |
| -2     | Subsolo 2 |
| -1     | Subsolo 1 |
| 0      | Térreo    |
| 1      | 1º Andar  |
| 2      | 2º Andar  |
| 3      | 3º Andar  |
| 4      | 4º Andar  |

---

## ⚙️ Funcionalidades

✅ Menu interativo

✅ Validação de entradas

✅ Escolha automática do elevador mais próximo

✅ Movimentação simulada andar por andar

✅ Atualização da posição dos elevadores

✅ Histórico de chamadas

✅ Tratamento de erros para entradas inválidas

---

## 🧠 Lógica Utilizada

A escolha do elevador é realizada através do cálculo da distância entre cada elevador e o andar de origem informado pelo usuário.

Exemplo:

```python
distancia_1 = abs(posicao_elevador_1 - origem)
distancia_2 = abs(posicao_elevador_2 - origem)
```

O elevador com menor distância é selecionado para realizar o atendimento da chamada.

---

## 💻 Tecnologias Utilizadas

* Python 3
* Visual Studio Code
* Git
* GitHub

---

## 👥 Integrantes do Grupo

* Lucas Cordeiro Soares
* Kaylla Kristiny Nascimento De Macedo
* Maria Heloísa Saturnina Silva
* Saulo Rodrigues Costa Filho

---

## 🔗 Repositório

GitHub:

https://github.com/lucascordeirosoares972-debug/Python-Elevador

---

## 📚 Disciplina

Lógica de Programação com Python

Prof.ª Maristela @maristelaoliveira

Senac DF – Análise e Desenvolvimento de Sistemas

---

### 🚀 Status do Projeto

Projeto concluído e funcional.
