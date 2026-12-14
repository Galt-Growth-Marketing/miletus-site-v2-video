# Site Miletus Engenharia — versão estática

Extraia o ZIP inteiro e abra `index.html` no navegador. A conexão com a internet permite carregar Sora e DM Sans pelo Google Fonts. O navegador usa fontes do sistema quando está offline.

## Páginas
- `index.html` — home: hero com vídeo e títulos rotativos, números, serviços, segmentos, obras de referência, quem somos, clientes e contato.
- `servicos.html` — uma aba para cada serviço. Os cards da home abrem a aba certa (ex.: `servicos.html#consultoria-tecnica-civil`).
- `portfolio.html` — as fichas de Obras e as galerias de registros de campo.
- `obras/*.html` — ficha de cada obra, todas no mesmo modelo.
- `creditos.html` — créditos das imagens de banco. Algumas licenças exigem o crédito; há link no rodapé.

## Arquivos
- `assets/style.css` e `assets/theme-p2.css` — base visual e tema da V2. Até 1.720 px (`--frame-width`), os fundos ocupam a largura da tela e o conteúdo central mantém o limite de 1.440 px (`--site-width`). Acima disso, a página mantém o tamanho de 1.720 px e só as laterais escuras crescem: hero, banners, fotos e textos não ampliam em monitores wide e ultrawide.
- `assets/main.js` — menu do celular, banners do hero, abas, galeria, formulário e animações.
- `assets/img/` — fotos; `assets/video/` — vídeo e imagem de abertura do hero; `assets/logos/` — logos dos clientes.
- `galerias.py` — ordem, imagens e legendas das galerias de Obras.
- `assets/topo-claro.svg` / `topo-escuro.svg` — textura de curvas de nível da seção de segmentos.
- `build.py` — **toda a copy do site está aqui**. Para mudar um texto, edite o arquivo e rode `python3 build.py`; as páginas HTML são geradas de novo. Se preferir editar direto nos HTML, tudo bem, mas aí não rode o build.py depois, ou as edições se perdem.

## Sistema visual
- Fontes:
  - Sora nos títulos e números;
  - DM Sans no texto.
- Cores:
  - escuro #1D1D1B;
  - dourado #D6A95F;
  - dourado escuro #A9803A;
  - grafite #5C5A5C;
  - bege #F7F5F0.
- Escala (desktop):

  | Nível | Tamanho |
  |---|---|
  | Hero | 46–96 px |
  | Título de página | 72 px |
  | Título de seção | 48–68 px |
  | Número | 30–46 px (unidade do mesmo tamanho) |
  | Card | 24 px |
  | Destaque | 22 px |
  | Texto | 17 px |
  | Pequeno | 14–15 px |
  | Rótulo | 12 px |

- Fotos sempre com camada escura uniforme. Sem sombra projetada.
- Hero: vídeo de fundo em loop e sem som. Os três títulos se alternam a cada 10 s, com barras clicáveis e gesto horizontal no celular. A troca de títulos é independente do vídeo.
- Galerias: use os botões, as setas do teclado ou o gesto horizontal no celular. A primeira imagem é exibida ao abrir a ficha e as demais carregam ao navegar. Se uma imagem falhar, a galeria avança para a próxima disponível.

## Formulário de contato

O ZIP vem com a opção **Abrir no e-mail** e um link direto para o WhatsApp. A primeira opção prepara a mensagem no aplicativo de e-mail do visitante. Ele conclui o envio no próprio aplicativo.

Quando houver um serviço de envio, defina a variável de ambiente `MILETUS_FORM_ENDPOINT` com a URL do endpoint e rode `python3 build.py` antes de publicar os arquivos. No Windows, use `python build.py` com a variável definida na mesma sessão. O formulário envia os campos por `POST` em `multipart/form-data`. O servidor precisa encaminhar a mensagem para a Miletus e devolver `204` ou uma resposta `2xx` com `Content-Type: application/json` e `{"ok": true}` para confirmar que aceitou o envio. Endpoints em outro domínio precisam aceitar a origem do site via CORS.

## Pendências antes de publicar
1. **Envio pelo site:** configurar e testar o endpoint de contato quando a hospedagem for definida.
2. **Tipografia:** os testes com outras fontes dependem das próximas referências.
3. **Logos de clientes:** alguns arquivos estão em baixa resolução (SEAG, Consórcio TPF).
4. **Endereço e horário de atendimento:** ainda não estão no rodapé.
