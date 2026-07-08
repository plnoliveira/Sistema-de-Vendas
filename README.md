# Sistema de Vendas — Tkinter + Persistência (pickle)

Sistema de vendas em Python com interface gráfica (Tkinter) e persistência por serialização (pickle), organizado em três camadas independentes:

- **Domínio (negócio):** `modelo.py` — classes `Produto`, `ItemVenda` e `Venda`. Sem Tkinter e sem pickle: apenas regras de negócio, que validam dados lançando exceções.
- **Persistência:** `persistencia.py` — `DAO` genérico (serializa qualquer objeto em arquivo `.pkl`) e os DAOs específicos `ProdutoDAO` e `VendaDAO`. Não conhece regras de negócio: trabalha com pares (chave, objeto).
- **Apresentação (GUI):** `tela_principal.py`, `tela_produtos.py`, `tela_venda.py`, `tela_historico.py` — todas as telas em Tkinter, independentes do domínio (usam as classes de negócio somente pela interface pública e delegam a gravação aos DAOs).
- **Programa principal:** `main.py` — monta as camadas, faz a carga inicial de produtos e inicia a tela principal.

## Como executar

```bash
python main.py
```

Requisito: Python 3.8+ (Tkinter já vem incluído na instalação padrão).
Os dados são gravados automaticamente em `produtos.pkl` e `vendas.pkl` na pasta do projeto.

## Funcionalidades

1. **Tela Principal** — menu do sistema (produtos, nova venda, histórico, sair).
2. **Gerenciar Produtos** — cadastrar, alterar preço e excluir produtos (com persistência imediata).
3. **Nova Venda** — número sequencial automático, adição/remoção de itens, subtotais, total e finalização (grava a venda em disco). O preço praticado é congelado no momento da venda.
4. **Histórico de Vendas** — consulta das vendas persistidas, com detalhes por item.

## Divisão do projeto em 5 contribuições

| Parte | Integrante | Arquivos | Responsabilidade |
|------|-----------|----------|------------------|
| 1 | Matheus Silva | `modelo.py` | Camada de domínio: classes `Produto`, `ItemVenda` e `Venda`, com encapsulamento, validações e regras de negócio (subtotal, total, finalização). |
| 2 | Felipe Azevedo | `persistencia.py` | Camada de persistência: `DAO` genérico com serialização via pickle (CRUD + cache) e DAOs específicos `ProdutoDAO` e `VendaDAO` (incluindo geração do próximo número de venda). |
| 3 | Pedro Lucas | `tela_principal.py`, `main.py` | Tela do Programa Principal (menu em Tkinter), integração das camadas, carga inicial de dados e ponto de entrada do sistema. |
| 4 | João Flávio | `tela_produtos.py` | Tela de gerenciamento de produtos: formulário, Treeview de listagem, ações de adicionar/alterar preço/excluir e tratamento de erros na interface. |
| 5 | Rogério Palafoz | `tela_venda.py`, `tela_historico.py` | Tela de registro de venda (combobox de produtos, itens, total, finalização) e tela de histórico/consulta das vendas persistidas. |

Sugestão de fluxo no Git: cada integrante trabalha em uma branch (`feature/modelo`, `feature/persistencia`, `feature/tela-principal`, `feature/tela-produtos`, `feature/tela-venda-historico`) e integra via pull request. Como as camadas se comunicam apenas por interfaces públicas (métodos dos DAOs e das classes de negócio), as cinco partes podem ser desenvolvidas em paralelo.
