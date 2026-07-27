import classes as cl

monstros = [
    ("Esqueleto", 100, (5, 15), (5, 10), (15, 27), "O Esqueleto pode parecer bem esquelético, mas tome cuidado com suas flechas!"),
    ("Zumbi", 100, (10, 17), (7, 13), (19, 30), "O Zumbi é conhecido por não pensar direito. tome cuidado com suas mordidas!"),  
    ("Bandido", 50, (10, 15), (50, 100), (10, 17), "Não se distraia nem por um segundo.. Poof!!"),
    ("Mabinho", 70, (15, 25), (10, 20), (10, 15), "Criatura mitologica! Pequenos gatinhos malvados!")]

monstros_tier_2 = [
    ("Orc", 120, (25, 35), (15, 25), (30, 60), "Verde, olhos grandes, um pedaço de madeira e muita força bruta! Seu dano é massivo!")]

super_monstros = [
    ("Super Esqueleto", 150, (30, 60), (40, 70), (40, 70), "Uma pilha de ossos com um grande cajado, com certeza daria bastante pó de ossos.."),
    ("Super Zumbi", 300, (60, 80), (50, 80), (50, 80), "Ele já foi um bom rapaz, conhecido como dinossauro do acre! Uma pena ter sido mordido por um zumbi..."),
    ("Dragão", 1000, (150, 200), (200, 500), (200, 500), "Ninguem nunca voltou pra contar historia.. Dizem que apenas o Draconato seria capaz de derrotar um Dragão..")]

jogador = cl.Jogadores("Aventureiro", "Guerreiro")

jogadores = [jogador]

cripta = cl.Cripta_dos_Mortos("Cripta")
criptas = [cripta]

frases_pre_ataque = ["Você pega sua espada, e então....", "Você se prepara, concentra suas forças e...", "Você mira sua espada, o encara nos olhos, e..."] #frases pra combate
direcoes = ["Norte", "Sul", "Leste", "Oeste"] #direcao aleatoria
f_exploracao = ["Você caminha em busca de novos desafios...", "Você procura por tesouros...", "Você busca suas aventuras..."] #explorando
f_exploracao_bem_sucedida = ["Você escutou alguns passos bem proximos...", "Você sentiu uma energia ruim...", "Você sentiu que alguem estava de observando..."]
f_anunciando_monstro = ["Você encontrou um", "Você se depara com um", "Você bate de frente com um", "Você é surpreendido por um"]
f_nada_aconteceu = ["Nada aconteceu...", "Você não encontrou nada...", "Você só escuta o barulho do silencio...", "O vazio da floresta cerca seus pensamentos..."] #exploracao mal sucedida
