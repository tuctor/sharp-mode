# Sharp Mode

App de foco: desafio de atenção de 1 minuto, sessão de foco, hábitos, sons, respiração e lições curtas.

## Como abrir

Abra `app/index.html` no navegador. É um arquivo único, sem instalação.

## Pastas

| Pasta | O que tem |
|---|---|
| `app/` | Versão atual: Rodada 11 |
| `versoes/` | Rodadas 7 e 10, para comparar ou voltar atrás |
| `conteudo/` | Lições das trilhas (`shark-skills.json`), ainda com nomes da marca antiga |
| `alteracoes/` | Scripts que transformam a Rodada 7 na 10 e na 11 |

Para recriar as rodadas e conferir se continuam iguais: `bash alteracoes/recriar.sh` (precisa de Python 3).

## O que falta para lançar

- O app é uma **prévia**: os dados ficam só no navegador de quem usa, e o ranking é simulado.
- O código React está compactado. O código-fonte original não está aqui.
- Faltam login, assinatura (Hotmart) e servidor. Os links de compra são provisórios.
- As lições estão dentro do arquivo do app. Antes de vender, elas devem vir do servidor, só para assinantes.
- A faixa "Usuário novo / Com histórico" no topo é só da prévia e deve sair.
- Falta testar em celulares reais: botão voltar no Android e início do som no iPhone.
