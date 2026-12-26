# FINAL ZONE • CS entre amigos

## Atualizar o servidor existente

Extraia o ZIP e envie os sete arquivos para a mesma pasta do repositório no GitHub. Mantenha os nomes, principalmente FINAL_ZONE_CS.html e server.py. Confirme o commit e aguarde o novo deploy. Caso o deploy automático esteja desligado, publique o último commit no Render. Reabra o jogo pelo link do serviço em todos os aparelhos. Os comandos permanecem iguais.

## Publicar pelo GitHub e Render

1. Extraia o ZIP. Crie um repositório no [GitHub](https://github.com/new). Pode ser privado.
2. No repositório, escolha **Add file → Upload files** ou **uploading an existing file**. Selecione os sete arquivos extraídos e confirme em **Commit changes**. Deixe render.yaml, cover.json, server.py, requirements.txt, FINAL_ZONE_CS.html, README.md e test_cs.py juntos na raiz.
3. No [Render](https://dashboard.render.com/), escolha **New → Blueprint** e conecte a conta GitHub. Selecione o repositório e a branch onde salvou os arquivos. Use render.yaml, confira o plano e confirme a implantação. Se o nome já estiver ocupado, altere o campo name no YAML para um nome único.
4. Ao aparecer **Live**, abra o endereço HTTPS do serviço. O mesmo link abre o jogo e conecta ao servidor. Para conferir a conexão HTTP, acrescente /fz ao endereço. A resposta deve conter "fz" com valor 1.
5. Abra a seleção de modos, entre em **Sala personalizada**, escolha 1x1, 2x2, 3x3 ou 4x4 e toque em **Criar sala**. Use **Convidar** ou envie o endereço e o código de cinco caracteres. Todos precisam usar o mesmo servidor. Os jogadores podem trocar de time. O dono pode iniciar quando os dois times estiverem completos.

## Configuração manual opcional

Se preferir **New → Web Service**, conecte o mesmo repositório, deixe Root Directory vazio e use Python 3. O comando de build é `pip install -r requirements.txt` e o de início é `python server.py`. Use /fz para Health Check Path. Escolha uma única instância. A porta vem de PORT. A conexão WebSocket usa /ws. Não precisa de banco de dados, chave de API nem GitHub Pages.

## Armas e controles

Em Sala personalizada, abra Armas. O dono pode mudar a opção até iniciar a partida.

- Compra por rodada é o padrão. Use os 15 segundos iniciais para comprar armas e proteção.
- Armas prontas permite que cada jogador escolha duas armas principais diferentes e uma pistola ou revólver em Suas armas. A seleção volta em cada rodada.
- Armas pelo mapa começa com uma pistola. Há 12 armas perto de cada base. Aproxime-se e toque na arma da lista para equipar. Com os espaços ocupados, a arma substituída fica no chão.

Sem loja, a contagem inicial é de 4 segundos. Em todos os formatos, cada jogador recebe um kit e uma granada por rodada. A mochila fica à esquerda, acima do kit e da granada. Segure o kit por 2,5 segundos para recuperar até 130 de vida. Toque na granada, segure Atirar para mirar e solte para lançar. O pavio dura 8 segundos a partir do momento em que você segura Atirar. O servidor usa as paredes da ilha para bloquear o dano de explosões. Mantenha cover.json junto de server.py.

Para validar, abra o endereço do serviço em dois dispositivos, crie uma sala 1x1 e confira se o outro jogador recebe a mesma regra. Use a mesma versão do jogo e do servidor em ambos.

## Regras

- O servidor incluído atende somente às salas CS na Ilha 09. A cada rodada, uma das nove cidades recebe as equipes. A partida comporta de 1 a 4 pessoas por equipe, com times completos e iguais. Os modos locais continuam no HTML. Os demais modos de sala dependem do servidor original.
- A primeira equipe a ganhar 4 rodadas vence. O combate dura até 100 segundos. No tempo limite, vence o time com mais sobreviventes, depois maior soma de vida. Empate total não dá ponto.
- Na compra por rodada, todos voltam com pistola. O saldo acumula até 6.000 moedas. A primeira rodada dá 1.100 e as seguintes dão 2.200, com 300 por eliminação. A loja oferece armas, coletes e capacetes. Jetpack e habilidades disponíveis no combate. Use os botões na tela ou as teclas G (jetpack) e V (habilidade). Sem fogo amigo. Uma granada pode ferir quem a lançou.
- Uma desconexão durante o combate elimina o jogador naquela rodada. Se a conexão voltar na mesma aba, ele pode retornar na rodada seguinte enquanto a partida estiver ativa. O carregamento inicial espera até dois minutos pelos participantes.
- As salas ficam na memória. Reiniciar ou atualizar o serviço encerra as partidas. O plano gratuito pode demorar para acordar. O servidor usa dados do navegador para posição e acertos. Use em grupos de confiança, sem garantia contra trapaças.

## Testar no computador

Com Python 3.12, na pasta do projeto, execute `python -m pip install -r requirements.txt` e depois `python test_cs.py`. O teste simula jogadores, acelera os tempos e confere os quatro formatos e a transmissão dos poderes. Para jogar, rode `python server.py` e abra http://localhost:8080.

[Guia de Blueprints](https://render.com/docs/infrastructure-as-code) · [WebSockets](https://render.com/docs/websocket) · [Hospedagem gratuita](https://render.com/docs/free)
