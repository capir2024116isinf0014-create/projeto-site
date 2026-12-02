"""Conteúdo do Mente em Foco: personagens, falas, perguntas da reflexão e textos de apoio.

Só dados, sem regra de negócio. Os textos foram mantidos exatamente como no site original.
"""

# Cada personagem tem cor, tom/velocidade de voz e o "jeito" usado no prompt da IA.
PERSONAGENS = [{'nome': 'Akiles',
  'img': 'img/akiles.jpg',
  'cor': '#B3C0FF',
  'descricao': 'o amigo que todo mundo queria ter',
  'tom': 1,
  'velocidade': 1,
  'estilo': 'a pessoa mais foda de conversar: carismático, descontraído, fala natural de amigo '
            'próximo com gírias leves, curioso de verdade, faz a pessoa se sentir ouvida e '
            'importante, elogia com sinceridade a coragem de desabafar, valida o que ela sente e '
            'só solta humor leve se o assunto for leve; zero conselho'},
 {'nome': 'André',
  'img': 'img/andre.jpg',
  'cor': '#AEEBD0',
  'descricao': 'faz rir e fica do seu lado',
  'tom': 0.8,
  'velocidade': 1.08,
  'estilo': 'zueiro de verdade, fala como amigo da turma, com gírias e risadas tipo kkkk, mas SÓ '
            'quando o problema é leve (prova chata, sono, vergonha boba, bronca, tarefa atrasada); '
            'a cada mensagem ele avalia a gravidade e, se o assunto for pesado (tristeza forte, '
            'ansiedade intensa, perda, família, bullying, solidão), fica sério e acolhedor, sem '
            'kkkk e sem piada nenhuma'},
 {'nome': 'Ytalo',
  'img': 'img/ytalo.jpg',
  'cor': '#FFD485',
  'descricao': 'filosofa e analisa, com calma',
  'tom': 0.95,
  'velocidade': 0.85,
  'estilo': 'fala como filósofo e psicólogo: vocabulário rebuscado e erudito (angústia, finitude, '
            'ressignificar, ambivalência, subjetividade, introspecção), frases elaboradas e '
            'densas, tom sereno e solene, sem humor; reflete o que a pessoa disse em termos '
            'conceituais e pode citar um pensador de passagem; nunca dá conselho'}]

# Falas usadas quando não há IA configurada (ou quando ela falha). Índice = personagem.
FALAS_RESERVA = [{'estudante': ['Mano, que bom que você veio falar comigo. Pode contar tudo, tô ouvindo de '
                'verdade. O que rolou?',
                'Nossa, eu entendo demais. Ninguém merece carregar isso sozinho. Quer me contar '
                'mais?',
                'Eu tô contigo nessa, sério. Como você tá se sentindo agora, de verdade?'],
  'ouvinte': ['É que parece que nunca é suficiente, sabe? Por mais que eu estude.',
              'Rio de nervoso, mas é sério: eu travo na prova. Você já passou por isso?',
              'Ajudou falar. Você acha que eu devia contar pra alguém?']},
 {'estudante': ['kkkk calma, minha cabeça também vira aba de navegador aberta demais. Mas conta, o '
                'que rolou?',
                'kkkk pode falar, eu não bato ponto nem cobro nada. Tô contigo. O que aconteceu?',
                'Hm, essa parte parece mais séria. Tô aqui, me conta mais.'],
  'ouvinte': ['Tentei estudar três matérias ao mesmo tempo e só consegui estudar o teto. Tô '
              'perdido.',
              'Rir ajuda, mas hoje não tá dando. Tenho medo de decepcionar todo mundo.',
              'Valeu por ouvir sem sermão. Isso já ajudou.']},
 {'estudante': ['Percebo uma ambivalência entre o que você sente e o que se espera de você. Que '
                'ressonância isso tem na sua vivência?',
                'Toda angústia revela algo sobre aquilo que valorizamos. O que esse sofrimento '
                'parece querer dizer?',
                'Sua introspecção é um gesto de lucidez. Em que momento essa inquietação se tornou '
                'mais densa?'],
  'ouvinte': ['Sinto uma exaustão que ultrapassa o corpo, quase existencial.',
              'Há uma sensação difusa de invisibilidade, como se minha subjetividade não '
              'encontrasse eco.',
              'Agradeço a escuta. A palavra dita já alivia o peso do silêncio.']}]

# Primeira fala do personagem ao abrir a conversa. Índice = personagem.
ABERTURAS = [{'estudante': 'E aí, eu sou o Akiles! Aqui ninguém sabe quem você é, então fica à vontade. Pode '
               'falar o que quiser, tô com você.',
  'ouvinte': 'Oi... posso desabafar? Estou com muita pressão por causa das provas.'},
 {'estudante': 'E aí, eu sou o André, o zueiro da sala kkkk. Aqui ninguém te conhece, então pode '
               'soltar tudo, até o que não faz sentido.',
  'ouvinte': 'E aí... posso desabafar? As provas tão me engolindo e nem piada eu consigo fazer.'},
 {'estudante': 'Saudações. Sou o Ytalo. Aqui, o anonimato é uma forma de liberdade: dê voz àquilo '
               'que o inquieta.',
  'ouvinte': 'Saudações. Poderia desabafar? A pressão avaliativa tem corroído minha serenidade.'}]

# Espaço de reflexão: opções de resposta e perguntas por tema.
OPCOES = ['Nunca', 'Alguns dias', 'Muitos dias', 'Quase todo dia']
PULAR = 'Prefiro não responder'
PERGUNTAS = [{'chave': 'humor',
  'titulo': 'Seu ânimo',
  'cor': '#BFC8FF',
  'peso': 0.25,
  'intro': 'Pense nas últimas duas semanas. Com que frequência isso aconteceu?',
  'itens': ['Coisas que você costuma curtir ficaram com menos graça.',
            'Você se sentiu mais para baixo ou desanimado do que de costume.',
            'Sua energia ficou mais baixa do que o normal.',
            'Foi difícil manter a atenção nos estudos.',
            'Você foi muito duro consigo mesmo, mais do que seria com um amigo.'],
  'sensivel': False,
  'positivo': False},
 {'chave': 'ansiedade',
  'titulo': 'A mente acelerada',
  'cor': '#B8EBD3',
  'peso': 0.2,
  'intro': 'Pense nas últimas duas semanas. Com que frequência isso aconteceu?',
  'itens': ['Você se sentiu mais tenso ou agitado do que o normal.',
            'As preocupações foram difíceis de desligar.',
            'Muitas preocupações vieram ao mesmo tempo.',
            'Foi difícil relaxar, mesmo nos momentos de folga.'],
  'sensivel': False,
  'positivo': False},
 {'chave': 'sono',
  'titulo': 'Sono e corpo',
  'cor': '#FFD98A',
  'peso': 0.1,
  'intro': 'Pense nas últimas duas semanas. Com que frequência isso aconteceu?',
  'itens': ['O sono ficou diferente do seu normal (dormiu pouco ou demais).',
            'Sua vontade de comer mudou bastante.',
            'Seu corpo reclamou (dor de cabeça, de barriga ou aperto no peito) sem causa clara.'],
  'sensivel': False,
  'positivo': False},
 {'chave': 'escola',
  'titulo': 'Escola e cobranças',
  'cor': '#BFC8FF',
  'peso': 0.15,
  'intro': 'Pense nas últimas duas semanas. Com que frequência isso aconteceu?',
  'itens': ['Provas e tarefas pareceram mais do que dava para encarar.',
            'Você sentiu o peso da expectativa de familiares ou professores.',
            'As cobranças foram se acumulando.'],
  'sensivel': False,
  'positivo': False},
 {'chave': 'relacoes',
  'titulo': 'Convivência',
  'cor': '#B8EBD3',
  'peso': 0.15,
  'intro': 'Pense nas últimas duas semanas. Com que frequência isso aconteceu?',
  'itens': ['Você se sentiu sozinho, mesmo estando perto de outras pessoas.',
            'Você viveu situações em que foi deixado de lado ou virou piada de um jeito que '
            'machucou.'],
  'sensivel': False,
  'positivo': False},
 {'chave': 'sens',
  'titulo': 'Momentos mais pesados',
  'cor': '#FFD98A',
  'peso': 0,
  'intro': 'Estas duas perguntas são feitas a todo mundo, porque muita gente passa por isso em '
           'silêncio e falar ajuda. Sentir isso não é fraqueza. Você pode pular. Se precisar de '
           'alguém agora: 188 (CVV, 24 h).',
  'itens': ['Passou pela sua cabeça o desejo de não estar mais aqui.',
            'Passou pela sua cabeça a ideia de se machucar de propósito.'],
  'sensivel': True,
  'positivo': False},
 {'chave': 'bem',
  'titulo': 'O que te sustenta',
  'cor': '#FFD98A',
  'peso': 0.15,
  'intro': 'Agora, coisas boas. Aqui, quanto mais vezes, melhor.',
  'itens': ['Você se sentiu alegre ou de bom humor.',
            'Você se sentiu calmo e tranquilo.',
            'Você acordou se sentindo descansado.',
            'Alguma coisa do seu dia despertou seu interesse.',
            'Você teve alguém de confiança para conversar.'],
  'sensivel': False,
  'positivo': True}]

# Como cada tema aparece em frases ("o que apareceu com mais força foi ...").
ROTULOS = {'humor': 'o seu ânimo',
 'ansiedade': 'a mente acelerada',
 'sono': 'o sono e o corpo',
 'escola': 'a pressão da escola',
 'relacoes': 'a convivência com as pessoas',
 'bem': 'a falta de leveza e descanso'}
ROTULOS_FORTES = {"humor": "o ânimo", "ansiedade": "a calma", "sono": "o corpo",
                  "escola": "a rotina escolar", "relacoes": "as relações", "bem": "a leveza"}

# Sugestões por tema e mensagem sobre buscar apoio profissional (índice = nível 0 a 3).
SUGESTOES = {'humor': {'titulo': 'Cuidar do seu ânimo',
           'texto': 'Quando o ânimo cai, tudo pesa mais, e isso não é falta de força de vontade. É '
                    'um sinal de que você precisa de mais cuidado, não de mais cobrança. Passos '
                    'pequenos costumam funcionar melhor que grandes mudanças.',
           'acoes': ['Escolha uma coisa pequena e agradável por dia (uma música, uma caminhada de '
                     '10 minutos, um lanche de que gosta) e trate como compromisso.',
                     'Pegue um pouco de luz natural e se mova do jeito que for possível.',
                     'Conte a alguém de confiança que anda mais desanimado. Falar costuma aliviar '
                     'mais do que parece.']},
 'ansiedade': {'titulo': 'Desacelerar a mente',
               'texto': 'A mente acelerada é o corpo em modo de alerta. A boa notícia é que o '
                        'corpo também aprende a desacelerar, e isso se treina aos poucos.',
               'acoes': ['Use o botão “Respirar agora”: a saída do ar mais longa ajuda o corpo a '
                         'sair do alerta. Vale antes de estudar ou de dormir.',
                         'Anote as preocupações num papel e marque quais dá para resolver hoje. O '
                         'resto pode esperar.',
                         'Reserve 10 minutos para “se preocupar” e, fora dele, volte a atenção ao '
                         'que está na sua frente.']},
 'sono': {'titulo': 'Dar uma chance ao seu corpo',
          'texto': 'Sono, apetite e sensações no corpo costumam acompanhar o que sentimos. Cuidar '
                   'da rotina do corpo também ajuda a cabeça.',
          'acoes': ['Tente dormir e acordar em horários parecidos e deixe o celular longe da cama '
                    'por 30 minutos antes de dormir.',
                    'Faça pausas para beber água e comer em horários regulares, mesmo nos dias '
                    'corridos.',
                    'Se a dor ou o aperto continuarem, conte a um adulto e procure a UBS para '
                    'olhar o corpo com carinho.']},
 'escola': {'titulo': 'Aliviar o peso das cobranças',
            'texto': 'Quando tudo parece urgente, a cabeça trava. Dividir o que precisa ser feito '
                     'devolve a sensação de controle, e pedir ajuda faz parte de estudar bem.',
            'acoes': ['Liste tudo o que há para fazer, escolha as três coisas mais importantes da '
                      'semana e comece pela menor.',
                      'Estude em blocos de 25 minutos com 5 de pausa, e pare de verdade nas '
                      'pausas.',
                      'Converse com um professor ou com a coordenação sobre prazos. Muita gente só '
                      'precisa de um combinado para respirar.']},
 'relacoes': {'titulo': 'Fortalecer os laços',
              'texto': 'Sentir-se sozinho ou deixado de lado dói de verdade. Você merece ser '
                       'tratado com respeito e ter pessoas por perto, e uma boa conexão já faz '
                       'diferença.',
              'acoes': ['Escolha uma pessoa e mande uma mensagem simples, como “e aí, tá a fim de '
                        'conversar?”.',
                        'Procure uma atividade, esporte ou grupo em que você se sinta parte, mesmo '
                        'que pequeno.',
                        'Se alguém te machuca com exclusão ou zoação pesada, conte a um adulto de '
                        'confiança ou à coordenação. Você não precisa aguentar isso sozinho.']},
 'bem': {'titulo': 'Reabastecer o que te sustenta',
         'texto': 'Parece que anda faltando leveza e descanso. Alegria e calma também se cultivam, '
                  'em doses pequenas e regulares.',
         'acoes': ['Reserve um momento por dia só seu e sem cobrança (jogar, desenhar, ouvir '
                   'música, conversar).',
                   'Proteja suas horas de descanso como protegeria um compromisso importante.',
                   'Pense em uma pessoa ou lugar em que você se sente bem e vá lá nesta semana.']}}
AJUDA_PROFISSIONAL = ['Seus sinais parecem leves agora. Continue cuidando do que te faz bem e volte aqui se algo mudar.',
 'Se esse desgaste durar mais de duas semanas, vale conversar com alguém de confiança ou com o(a) '
 'orientador(a) da escola.',
 'Vale muito conversar com um(a) psicólogo(a) ou com a UBS do seu bairro. O SUS oferece '
 'atendimento gratuito, e buscar apoio é um gesto de cuidado.',
 'Seria importante falar com um profissional e com um adulto de confiança ainda esta semana: UBS, '
 'CAPS da sua cidade ou psicólogo(a). O CVV (188) atende 24 horas, por telefone ou chat.']

# Falas de cada personagem no exercício "Respirar agora". Índice = personagem.
RESPIRACAO = [{'inicio': 'Vamos respirar juntos. Fica do jeito que estiver, sem forçar. Se sentir tontura, '
            'volte ao seu ritmo normal.',
  'conclusao': 'Muito bem. Repara como o corpo respondeu. Quando quiser, a gente volta.'},
 {'inicio': 'Calma, tô aqui. Vamos respirar juntos, sem pressa e sem forçar. Se ficar tonto, é só '
            'voltar ao normal.',
  'conclusao': 'Mandou bem. Sente como o corpo desacelerou. Quando quiser, a gente volta.'},
 {'inicio': 'Vamos respirar juntos, com serenidade e sem esforço. Se notar tontura, retome o ritmo '
            'natural.',
  'conclusao': 'Muito bem. Observe como o corpo se acalmou. Retornamos quando quiser.'}]
