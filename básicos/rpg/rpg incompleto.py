from random import randint
from time import sleep
pv = 0
turn = 1
turnm = 0
crit = 0
ca = 0
cat = 0
timer = 0
gold = 0
mana = 0
cam = 0
pvm = 0
dmg = 0
dmgm = 0
dice = 0
boost = 0
hab = 0
conf = -1
shop = 0
wandd = 0
potions = 0
weapons = 0
peqw = 0
medw = 0
bigw = 0
itens = []
c = 0
modec = 0
heal = 0
equip = []
fire = 0
ice = 0
fireef = 0
firem = 0
iceef = 0
war = 0
spells = []
dead = 0
def mage():
    global pv,ca,gold,mana,spells
    pv = 15
    ca = 12
    mana = 20
    spells = ['Bola de fogo','Nevasca','Esferas de energia','Lança cromatica','Raio','Escudo']
    gold = randint(20,30)
def warrior():
    global pv,ca,gold,hab,spells
    pv = 20
    ca = 14
    spells = []
    gold = randint(30,40)
    hab = 2
def rogue():
    global pv,ca,gold,hab,spells
    pv = 10
    ca = 16
    spells = []
    gold = randint(20,30)
    hab = 2
while conf ==-1: #escolha de classes
    print('As classes são:')
    print('\033[31;4;1mGuerreiro\033[m, \033[34;1;4mMago\033[m, \033[1;4;33mLadino\033[m')
    role = str(input('Escolha sua classe:\n'))
    role = role.lower
    conf = 0
    sleep(1)
    while conf ==0:
        if 'mago' in role():
            mage()
            print('O Mago possue forte capacidade de dano, porém pouca vida')
            sleep(1)
            print('Para o Mago, beber poções é uma ação extra')
            sleep(1)
            print('O Mago é a única classe que pode usar Varinha')
            sleep(1)
            print('Você possue maestria com armas pequenas')
            sleep(1)
            print(f'Seus Atributos são: PV:\033[32m {pv}\033[m; CA:\033[33m {ca}\033[m; Mana:\033[34m {mana}\033[m e seu gold varia de 20 a 30')
            sleep(1)
            print('Possue um grimório com 6 magias:')
            sleep(1)
            print(spells)
            sleep(1)
            choose = str(input('deseja escolher Mago?\n'))
            choose = choose.lower
            if 'sim' in choose():
                conf = 1
                sleep(1)
                print('Você escolheu \033[34mMago\033[m')
                mage()
                c = 1
            elif 'não' or 'nao' in choose():
                conf = -1
                sleep(1)
                print('-'*50)
                sleep(1)
        elif 'guerreiro' in role():
            warrior()
            print('O Guerreiro possue muita vida, porém seus recursos são mais caros')
            sleep(1)
            print(f'Seus Atributos são: PV:\033[32m {pv}\033[m; CA:\033[33m {ca}\033[m; e seu gold varia de 30 a 40')
            sleep(1)
            print('Você possue maestria com armas médias e grandes')
            sleep(1)
            print('você possue a habilidade: Fúria (Seu próximo dano simples é 2x, não duplica critico)')
            sleep(1)
            print('Você possue 2 usos dela')
            sleep(1)
            choose = str(input('deseja escolher Guerreiro?\n'))
            choose = choose.lower
            if 'sim' in choose():
                conf = 1
                sleep(1)
                print('Você escolheu \033[31mGuerreiro\033[m')
                warrior()
                c = 2
            elif 'não' or 'nao' in choose():
                conf = -1
                sleep(1)
                print('-'*50)
                sleep(1)
        elif 'ladino' in role():
            rogue()
            print('O ladino é mais dificil de ser acertado, porém tem pouca vida')
            sleep(1)
            print(f'Seus Atributos são: PV:\033[32m {pv}\033[m; CA:\033[33m {ca}\033[m; e seu gold varia de 20 a 30')
            sleep(1)
            print('Você possue maestria com armas pequenas e médias')
            sleep(1)
            print('você possue a habilidade: Furtividade (Ataque duplo, e +2 na CA por 1 turno)')
            sleep(1)
            print('Você possue 2 usos dela')
            sleep(1)
            choose = str(input('deseja escolher Ladino?\n'))
            choose = choose.lower
            if 'sim' in choose():
                conf = 1
                sleep(1)
                print('Você escolheu \033[33mLadino\033[m')
                rogue()
                c = 3
            elif 'não' or 'nao' in choose():
                conf = -1
                sleep(1)
                print('-'*50)
                sleep(1)
        elif 'exit' in role():
            exit()
def market():
    global shop, potions, peqw, medw, bigw, weapons
    potions = ['Vida P','Vida G','Mana P', 'Mana G','2x Attack', 'Insta Crit']
    peqw = ['Adaga','Tomahawk','Varinha']
    medw = ['Espada','2 Adagas']
    bigw = ['Machado','Espada Longa']
    weapons = [peqw,medw,bigw]
    shop = [potions,weapons]
sleep(1)
sh = str(input('Deseja ir para o mercado ou direto pra batalha?\n'))
sh = sh.lower
if 'mer' in sh():
    marketc = 1
    market()
    sleep(1)
    print(f'Você possue \033[1;33m{gold}\033[m de gold')
    sleep(1)
    print('-'*50)
    while marketc ==1: #market
        sleep(1)
        sh1 = str(input('Na loja temos:\n\033[1;36mPoções\n\033[1;31mArmas\n\033[mQual deseja ver?\n\033[1;4;31mSair\033[m\n'))
        sh1 = sh1.lower
        if 'po' in sh1():
            sleep(1)
            print(potions)
            sleep(1)
            shp = str(input('Qual deseja comprar?\n'))
            shp = shp.lower
            sleep(1)
            if 'vida p' in shp():
                print('A \033[4;36mPoção de Vida Pequena\033[m cura 1d4 de vida + 10% e custa 5 de gold')
                sleep(1)
                shpp = str(input('deseja comprar a \033[4;36mPoção de Vida Pequena\033[m?\n'))
                shpp = shpp.lower
                sleep(1)
                if 'sim' in shpp():
                    if gold >= 5:
                        print('\033[1;33mVocê comprou o item\033[m')
                        gold = gold - 5
                        sleep(1)
                        print(f'Seu gold atual é {gold}')
                        itens.append('Poção de Vida P')
                        sleep(1)
                        print(f'Você possue {itens} no seu inventario')
                        print('-'*50)
                    else:
                        print('\033[1;4;31mVocê não possue gold suficiente\033[m')
                        sleep(1)
                        print('-'*50)
                else:
                    sleep(1)
                    print('-'*50)
            elif 'vida g' in shp():
                print('A \033[4;36mPoção de Vida Grande\033[m cura 1d8 de vida + 30% e custa 10 de gold')
                sleep(1)
                shpp = str(input('deseja comprar a \033[4;36mPoção de Vida Grande\033[m?\n'))
                shpp = shpp.lower
                sleep(1)
                if 'sim' in shpp():
                    if gold >= 10:
                        print('\033[1;33mVocê comprou o item\033[m')
                        gold = gold - 10
                        sleep(1)
                        print(f'Seu gold atual é {gold}')
                        itens.append('Poção de Vida G')
                        sleep(1)
                        print(f'Você possue {itens} no seu inventario')
                        print('-'*50)
                    else:
                        print('\033[1;4;31mVocê não possue gold suficiente\033[m')
                        sleep(1)
                        print('-'*50)
                else:
                    sleep(1)
                    print('-'*50)
            elif 'mana p' in shp() and mana!=0:
                print('A \033[4;36mPoção de Mana Pequena\033[m recupera 1d6 de mana e custa 5 de gold')
                sleep(1)
                shpp = str(input('deseja comprar a \033[4;36mPoção de Mana Pequena\033[m?\n'))
                shpp = shpp.lower
                sleep(1)
                if 'sim' in shpp():
                    if gold >= 5:
                        print('\033[1;33mVocê comprou o item\033[m')
                        gold = gold - 5
                        sleep(1)
                        print(f'Seu gold atual é {gold}')
                        itens.append('Poção de Mana P')
                        sleep(1)
                        print(f'Você possue {itens} no seu inventario')
                        print('-'*50)
                    else:
                        print('\033[1;4;31mVocê não possue gold suficiente\033[m')
                        sleep(1)
                        print('-'*50)
            elif 'mana g' in shp() and mana!=0:
                print('A \033[4;36mPoção de Mana Grande\033[m recupera 1d12 de mana + 10% e custa 10 de gold')
                sleep(1)
                shpp = str(input('deseja comprar a \033[4;36mPoção de Mana Grande\033[m?\n'))
                shpp = shpp.lower
                sleep(1)
                if 'sim' in shpp():
                    if gold >= 10:
                        print('\033[1;33mVocê comprou o item\033[m')
                        gold = gold - 10
                        sleep(1)
                        print(f'Seu gold atual é {gold}')
                        itens.append('Poção de Mana G')
                        sleep(1)
                        print(f'Você possue {itens} no seu inventario')
                        print('-'*50)
                    else:
                        print('\033[1;4;31mVocê não possue gold suficiente\033[m')
                        sleep(1)
                        print('-'*50)
            elif 'attack' in shp():
                if '2x Attack' in potions:
                    print('A \033[4;36mPoção 2x Attack\033[m te da um ataque duplo no turno e custa 15 de gold')
                    sleep(1)
                    print('Você pode ter apenas uma \033[4;36mPoção 2x Attack\033[m')
                    sleep(1)
                    shpp = str(input('deseja comprar a \033[4;36mPoção 2x Attack\033[m?\n'))
                    shpp = shpp.lower
                    sleep(1)
                    if 'sim' in shpp():
                        if gold >= 15:
                            print('\033[1;33mVocê comprou o item\033[m')
                            gold = gold - 15
                            sleep(1)
                            print(f'Seu gold atual é {gold}')
                            itens.append('Poção 2x Attack')
                            sleep(1)
                            print(f'Você possue {itens} no seu inventario')
                            print('-'*50)
                            potions.remove('2x Attack')
                        else:
                            print('\033[1;4;31mVocê não possue gold suficiente\033[m')
                            sleep(1)
                            print('-'*50)
                else:
                    print('Você já possue \033[4;36mPoção de 2x Attack\033[m no seu inventário.')
                    sleep(1)
                    print(itens)
                    sleep(1)
                    print('-'*50)
            elif 'crit' in shp():
                if 'Insta Crit' in potions:
                    print('A \033[4;36mPoção Insta Crit\033[m te da um critico no turno e custa 15 de gold')
                    sleep(1)
                    print('Você pode ter apenas uma \033[4;36mPoção Insta Crit\033[m')
                    sleep(1)
                    shpp = str(input('deseja comprar a \033[4;36mPoção Insta Crit\033[m?\n'))
                    shpp = shpp.lower
                    sleep(1)
                    if 'sim' in shpp():
                        if gold >= 15:
                            print('\033[1;33mVocê comprou o item\033[m')
                            gold = gold - 15
                            sleep(1)
                            print(f'Seu gold atual é {gold}')
                            itens.append('Poção Insta Crit')
                            sleep(1)
                            print(f'Você possue {itens} no seu inventario')
                            print('-'*50)
                            potions.remove('Insta Crit')
                        else:
                            print('\033[1;4;31mVocê não possue gold suficiente\033[m')
                            sleep(1)
                            print('-'*50)
                else:
                    print('Você já possue \033[4;36mPoção de Insta Crit\033[m no seu inventário.')
                    sleep(1)
                    print(itens)
                    sleep(1)
                    print('-'*50)
            elif 'mana p' in shp() and mana == 0:
                print('\033[1;31mApenas o Mago pode comprar poções de mana.\033[m')
            elif 'mana g' in shp() and mana == 0:
                print('\033[1;31mApenas o Mago pode comprar poções de mana.\033[m')
        
        elif 'ar' in sh1():
            sleep(1)
            shp = str(input('Deseja ver as \033[4;33mPequenas\033[m, \033[4;35mMédias\033[m ou \033[31;4mGrandes?\033[m\n'))
            shp = shp.lower
            sleep(1)
            if 'peq' in shp() and c !=2:
                print('As armas \033[4;33mPequenas\033[m são:')
                print(peqw)
                sleep(1)
                shpp = str(input('Qual arma deseja comprar?\n'))
                shpp = shpp.lower
                sleep(1)
                if 'ada' in shpp():
                    print('A \033[33mAdaga\033[m possue um damage de 1d4 e +2 para acertar (10 gold)')
                    sleep(1)
                    shpw = str(input('Deseja comprar \033[33mAdaga\033[m?\n'))
                    shpw = shpw.lower
                    sleep(1)
                    if 'sim' in shpw():
                        if gold>=10:
                            print('\033[1;33mVocê comprou o item\033[m')
                            gold = gold - 10
                            sleep(1)
                            print(f'Seu gold atual é {gold}')
                            itens.append('Adaga')
                            sleep(1)
                            print(f'Você possue {itens} no seu inventario')
                            print('-'*50)
                        else:
                            print('\033[1;4;31mVocê não possue gold suficiente\033[m')
                            sleep(1)
                            print('-'*50) 
                elif 'toma' in shpp():
                    print('O \033[33mtomahawk\033[m possue um damage de 2 a 5 e +1 para acertar (10 gold)')
                    sleep(1)
                    shpw = str(input('Deseja comprar \033[33mTomahawk\033[m?\n'))
                    shpw = shpw.lower
                    sleep(1)
                    if 'sim' in shpw():
                        if gold>=10:
                            print('\033[1;33mVocê comprou o item\033[m')
                            gold = gold - 10
                            sleep(1)
                            print(f'Seu gold atual é {gold}')
                            itens.append('Tomahawk')
                            sleep(1)
                            print(f'Você possue {itens} no seu inventario')
                            print('-'*50)
                        else:
                            print('\033[1;4;31mVocê não possue gold suficiente\033[m')
                            sleep(1)
                            print('-'*50) 
                elif 'var' in shpp() and c==1:
                    print('A \033[33mVarinha\033[m aumenta o damage das suas magias em 1 e +2 para acertar (10 gold)')
                    sleep(1)
                    shpw = str(input('Deseja comprar \033[33mVarinha\033[m?\n'))
                    shpw = shpw.lower
                    sleep(1)
                    if 'sim' in shpw():
                        if gold>=10:
                            print('\033[1;33mVocê comprou o item\033[m')
                            gold = gold - 10
                            sleep(1)
                            print(f'Seu gold atual é {gold}')
                            itens.append('Varinha')
                            sleep(1)
                            print(f'Você possue {itens} no seu inventario')
                            print('-'*50)
                        else:
                            print('\033[1;4;31mVocê não possue gold suficiente\033[m')
                            sleep(1)
                            print('-'*50) 
                elif 'var' in shpp() and c !=1:
                    print('\033[1;31mApenas o Mago pode usar a varinha.\033[m')
                    sleep(1)
                    print('-'*50)
            elif 'peq' in shp() and c==2:
                print('\033[4;1;31mVocê não possue maestria com armas pequenas.\033[m')
                sleep(1)
                print('-'*50)

            elif 'méd' in shp() and c >= 2:
                print('As armas \033[4;35mMédias\033[m são:')
                print(medw)
                sleep(1)
                shpp = str(input('Qual arma deseja comprar?\n'))
                shpp = shpp.lower
                sleep(1)
                if 'esp' in shpp():
                    print('A \033[35mEspada\033[m possue um damage de 2 a 7 e +2 para acertar (15 gold)')
                    sleep(1)
                    shpw = str(input('Deseja comprar \033[35mEspada\033[m?\n'))
                    shpw = shpw.lower
                    sleep(1)
                    if 'sim' in shpw():
                        if gold>=15:
                            print('\033[1;33mVocê comprou o item\033[m')
                            gold = gold - 15
                            sleep(1)
                            print(f'Seu gold atual é {gold}')
                            itens.append('Espada')
                            sleep(1)
                            print(f'Você possue {itens} no seu inventario')
                            print('-'*50)
                        else:
                            print('\033[1;4;31mVocê não possue gold suficiente\033[m')
                            sleep(1)
                            print('-'*50) 

                if 'adag' in shpp():
                    print('As \033[35m2 Adagas\033[m possuem um ataque duplo de dano 1 a 4 (15 gold)')
                    sleep(1)
                    print('No caso da sua classe ser Ladino, você recebe +2 para acertar')
                    sleep(1)
                    shpw = str(input('Deseja comprar \033[35m2 Adagas\033[m?\n'))
                    shpw = shpw.lower
                    sleep(1)
                    if 'sim' in shpw():
                        if gold>=15:
                            print('\033[1;33mVocê comprou o item\033[m')
                            gold = gold - 15
                            sleep(1)
                            print(f'Seu gold atual é {gold}')
                            itens.append('2 Adagas')
                            sleep(1)
                            print(f'Você possue {itens} no seu inventario')
                            print('-'*50)
                        else:
                            print('\033[1;4;31mVocê não possue gold suficiente\033[m')
                            sleep(1)
                            print('-'*50) 
            elif 'méd' in shp() and c<2:
                print('\033[4;1;31mVocê não possue maestria com armas médias.\033[m')
                sleep(1)
                print('-'*50)

            elif 'gra' in shp() and c == 2:
                print('As armas \033[4;31mGrandes\033[m são:')
                print(bigw)
                sleep(1)
                shpp = str(input('Qual arma deseja comprar?\n'))
                shpp = shpp.lower
                sleep(1)
                if 'mac' in shpp():
                    print('O \033[31mMachado\033[m possue um damage de 4 a 8 +3, e +1 para acertar (20 gold)')
                    sleep(1)
                    shpw = str(input('Deseja comprar \033[31mMachado\033[m?\n'))
                    shpw = shpw.lower
                    sleep(1)
                    if 'sim' in shpw():
                        if gold>=20:
                            print('\033[1;33mVocê comprou o item\033[m')
                            gold = gold - 20
                            sleep(1)
                            print(f'Seu gold atual é {gold}')
                            itens.append('Machado')
                            sleep(1)
                            print(f'Você possue {itens} no seu inventario')
                            print('-'*50)
                        else:
                            print('\033[1;4;31mVocê não possue gold suficiente\033[m')
                            sleep(1)
                            print('-'*50)
                if 'esp' in shpp():
                    print('A \033[31mEspada Longa\033[m possue um damage de 3 a 7 +1, e +3 para acertar (20 gold)')
                    sleep(1)
                    shpw = str(input('Deseja comprar \033[31mEspada Longa\033[m?\n'))
                    shpw = shpw.lower
                    sleep(1)
                    if 'sim' in shpw():
                        if gold>=20:
                            print('\033[1;33mVocê comprou o item\033[m')
                            gold = gold - 20
                            sleep(1)
                            print(f'Seu gold atual é {gold}')
                            itens.append('Espada Longa')
                            sleep(1)
                            print(f'Você possue {itens} no seu inventario')
                            print('-'*50)
                        else:
                            print('\033[1;4;31mVocê não possue gold suficiente\033[m')
                            sleep(1)
                            print('-'*50)
            elif 'gra' in shp() and c!=2:
                print('\033[4;1;31mVocê não possue maestria com armas grandes.\033[m')
                sleep(1)
                print('-'*50)

        elif 'sa' in sh1():
            marketc = 0
sleep(1)
print('')
print('')
print('')
print('')
print('')
print('-'*50)
print('')
print('')
print('')
print('')
print('')
sleep(1)
while modec == 0: #escolha do modo
    print('Existem 2 modos de jogo: \033[31mbatalha\033[m e \033[33mhistória\033[m.')
    sleep(1)
    mode = str(input('Qual modo deseja escolher?\n'))
    mode = mode.lower
    sleep(1)
    if 'his' in mode():
        print('No modo história você passa por 4 niveis.')
        sleep(1)
        print('cada um com um monstro diferente, sendo o level 4 o boss.')
        sleep(1)
        print('após cada nível você ganha gold e oportunidade de comprar itens na loja')
        sleep(1)
        modec = str(input('Deseja escolher modo \033[33mhistória\033[m?\n'))
        modec = modec.lower
        sleep(1)
        if 'sim' in modec():
            print('Você escolheu \033[4;33mModo História\033[m')
            modec = 1
            sleep(1)
        else:
            modec = 0
            print('-'*50)
            sleep(1)

    elif 'bat' in mode():
        print('O modo batalha você enfrenta apenas 1 monstro')
        sleep(1)
        print('Sendo ele aleatorio, e podendo ser um Boss')
        sleep(1)
        modec = str(input('Deseja escolher modo \033[31mbatalha\033[m?\n'))
        modec = modec.lower
        sleep(1)
        if 'sim' in modec():
            print('Você escolheu \033[4;31mModo Batalha\033[m')
            modec = 2
            sleep(1)  
        else:
            modec = 0
            print('-'*50)
            sleep(1)
def dmgs():
    global dmg, dice,boost,cam,pvm,crit,turnm,war
    if crit == 1:
        dice = 20
        crit = 0
    if (dice - boost) == 20:
        dmg*2
        print('\033[1;31mDano Critico\033[m')
        pvm = pvm-dmg
    elif (dice - boost) == 1:
        dmg*0
        print('\033[1;37mErro Critico\033[m')
        sleep(1)
        print('O monstro pode atacar 2x')
        turnm = turnm+1
    if cam <= dice and (dice-boost)!=20:
        if war == 1:
            dmg = dmg*2
            pvm = pvm-dmg
            war = 0
        else:
            pvm = pvm-dmg
        print('Você Acertou')
    elif cam > dice and (dice-boost)!=1:
        print('Você Errou')

def dagger():
    global dmg,dice,boost,cam,pvm,turn,crit,turnm
    boost = 2
    dmg = randint(1,4)
    dice = randint(1,20)+boost
    turn = turn-1
    dmgs()
def toma():
    global dmg,dice,boost,cam,pvm,turn,crit,turnm
    boost = 1
    dmg = randint(2,5)
    dice = randint(1,20)+boost
    turn = turn-1
    dmgs()
def wand():
    global wandd
    wandd = 1
def sword():
    global dmg,dice,boost,cam,pvm,turn,crit,turnm,war
    boost = 2
    dmg = randint(2,7)
    dice = randint(1,20)+boost
    turn = turn-1
    dmgs()
def dagger2():
    global dmg,dice,boost,cam,pvm,turn,crit,turnm,dda
    dda = 2
    while dda != 0:
        dmg = randint(1,4)
        dice = (1,20)
        boost = 0
        if c==3:
            boost = 2
            dice = randint(1,20)+boost
        if crit == 1:
            dice = 20
            crit = 0
        if (dice - boost) == 20:
            dmg*2
            print('\033[1;31mDano Critico\033[m')
            pvm = pvm-dmg
        elif (dice - boost) == 1:
            dmg*0
            print('\033[1;37mErro Critico\033[m')
            sleep(1)
            print('O monstro pode atacar 2x')
            turnm = turnm+1
        if cam <= dice and (dice-boost)!=20:
            if war == 1:
                dmg = dmg*2    
                pvm = pvm-dmg
                war = 0
            else:
                pvm = pvm-dmg
                print('Você Acertou')
        elif cam > dice and (dice-boost)!=1:
            print('Você Errou')
        dda = dda-1  
def axe():
    global dmg,dice,boost,cam,pvm,turn,crit,turnm
    boost = 1
    dmg = randint(4,8)+3
    dice = randint(1,20)+boost
    turn = turn-1
    dmgs()
def longsword():
    global dmg,dice,boost,cam,pvm,turn,crit,turnm
    boost = 3
    dmg = randint(3,7)+1
    dice = randint(1,20)+boost
    turn = turn-1
    dmgs()

def healp():
    global heal,pv,turn,mana
    heal = randint(1,4)
    pv = pv+heal+(int(pv*0.1))
    turn = turn-1
    if mana != 0:
        turn = turn +1
def healg():
    global heal,pv,turn,mana
    turn = turn-1
    heal = randint(1,8)
    pv = pv+heal+(int(pv*0.3))
    if mana != 0:
        turn = turn +1
def manap():
    global mana,heal,turn
    heal = randint(1,6)
    mana = mana+heal
def manag():
    global mana,heal,turn
    heal = randint(1,12)
    mana = mana+heal+(int(mana*0.1))
def attack2():
    global turn
    turn = 2
def instacrit():
    global crit,mana
    crit = 1
    turn = turn - 1
    if mana != 0:
        turn = turn +1

def fireball():
    global dmg,mana,dice,crit,pvm,turnm,fire,fireef,turn,wandd
    if mana >= 8:
        dmg = randint(4,8)
        dice = randint(1,25)
        fire = randint(1,3)
        mana = mana - 8
        turn = turn -1
        if wandd == 1:
            dmg = dmg + 1
        if crit == 1:
            dice = 25
            crit = crit-1
        if dice == 25:
            dmg*2
            print('\033[1;31mDano Critico\033[m')
        elif dice == 1:
            dmg*0
            print('\033[1;37mErro Critico\033[m')
            sleep(1)
            print('O monstro pode atacar 2x')
            turnm = turnm+1

        if fire == 3 and dice != 1:
            fireef = randint(1,3)
        if dice != 1:
            pvm = pvm-dmg
    else:
        print('\033[1;4;35mVocê não possue mana suficiente\033[m')
def blizzard():
    global dmg,mana,dice,pvm,turnm,ice,iceef,turn,cam,boost,wandd
    if mana >= 6:
        dmg = randint(2,6)
        dice = randint(1,20)
        ice = randint(1,3)
        mana = mana - 6
        turn = turn -1
        if wandd == 1:
            boost = 2
            dmg = dmg + 1
        if dice == 1:
            dmg*0
            print('\033[1;37mErro Critico\033[m')
            sleep(1)
            print('O monstro pode atacar 2x')
            turnm = turnm+1
        if cam <= (dice+boost):
            if ice == 3:
                iceef = 1
            pvm = pvm-dmg
            print('Você Acertou')
        elif cam > (dice+boost):
            print('Você Errou')

    else:
        print('\033[1;4;35mVocê não possue mana suficiente\033[m')
def energyball():
    global dmg,mana,dice,crit,pvm,turnm,turn,wandd
    if mana >= 2:
        dmg = randint(2,4)
        dice = randint(1,20)
        mana = mana - 2
        turn = turn -1
        if wandd == 1:
            dmg = dmg + 1
        if crit == 1:
            dice = 20
            crit = crit-1
        if dice == 20:
            dmg*2
            print('\033[1;31mDano Critico\033[m')
        elif dice == 1:
            dmg*0
            print('\033[1;37mErro Critico\033[m')
            sleep(1)
            print('O monstro pode atacar 2x')
            turnm = turnm+1
        elif dice != 1:
            pvm = pvm-dmg
    else:
        print('\033[1;4;35mVocê não possue mana suficiente\033[m')
def spear():
    global dmg,mana,dice,pvm,turnm,ice,iceef,turn,cam,boost,wandd,fire,fireef
    if mana >= 6:
        mana = mana - 6
        type = str(input('Qual elemento?\n'))
        type = type.lower
        if 'fo' in type():
            dmg = randint(4,6)
            dice = randint(1,20)
            fire = randint(1,10)
            turn = turn -1
            if wandd == 1:
                boost = 2
                dmg = dmg + 1
            if dice == 1:
                dmg*0
                print('\033[1;37mErro Critico\033[m')
                sleep(1)
                print('O monstro pode atacar 2x')
                turnm = turnm+1
            elif cam <= (dice+boost):
                pvm = pvm-dmg
                if fire == 10:
                    fireef = randint(1,3)
                print('Você Acertou')
            elif cam > (dice+boost):
                print('Você Errou')
        if 'ge' in type():
            dmg = randint(2,4)
            dice = randint(1,20)
            ice = randint(1,10)
            turn = turn -1
            if wandd == 1:
                boost = 2
                dmg = dmg + 1
            if dice == 1:
                dmg*0
                print('\033[1;37mErro Critico\033[m')
                sleep(1)
                print('O monstro pode atacar 2x')
                turnm = turnm+1
            elif cam <= (dice+boost):
                if ice == 10:
                    iceef = 1
                pvm = pvm-dmg
                print('Você Acertou')
            elif cam > (dice+boost):
                print('Você Errou')
        if 'en' in type():
            dmg = randint(4,8)
            dice = randint(1,20)
            turn = turn -1
            if wandd == 1:
                boost = 2
                dmg = dmg + 1
            if dice == 1:
                dmg*0
                print('\033[1;37mErro Critico\033[m')
                sleep(1)
                print('O monstro pode atacar 2x')
                turnm = turnm+1
            elif cam <= (dice+boost):
                pvm = pvm-dmg
                print('Você Acertou')
            elif cam > (dice+boost):
                print('Você Errou')
        if 'lu' in type():
            dmg = randint(3,5)
            dice = randint(1,20)
            boost = 3
            turn = turn -1
            if wandd == 1:
                boost = boost+2
                dmg = dmg + 1
            if dice == 1:
                dmg*0
                print('\033[1;37mErro Critico\033[m')
                sleep(1)
                print('O monstro pode atacar 2x')
                turnm = turnm+1
            elif cam <= (dice+boost):
                pvm = pvm-dmg
                print('Você Acertou')
            elif cam > (dice+boost):
                print('Você Errou')

    else:
        print('\033[1;4;35mVocê não possue mana suficiente\033[m')
def lightning():
    global dmg,dice,pvm,turnm,turn,cam,boost,wandd
    dmg = randint(1,3)
    dice = randint(1,20)
    if wandd == 1:
        boost = 2
        dmg = dmg+1
    if crit == 1:
        dice = 20
        crit = 0
    if (dice - boost) == 20:
        dmg*2
        print('\033[1;31mDano Critico\033[m')
        pvm = pvm-dmg
    elif (dice - boost) == 1:
        dmg*0
        print('\033[1;37mErro Critico\033[m')
        sleep(1)
        print('O monstro pode atacar 2x')
        turnm = turnm+1
    elif cam <= dice and dice !=20:
        pvm = pvm-dmg
        print('Você Acertou')
    elif cam > dice and dice!=1:
        print('Você Errou')
def shield():
    global ca,cat,mana,timer
    if mana >= 4:
        cat = 2
        ca = ca+cat
        timer = randint(1,4)

def fury():
    global hab,c,war
    if c == 2:
        if hab != 0:
            hab = hab-1
            war = 1
        elif hab == 0:
            print('Você não possue mais habilidade')
    elif c != 2:
        print('\033[1;31mApenas o Guerreiro pode usar essa habilidade\033[m')
def furt():
    global hab,c,cat,timer,ca
    if c == 3:
        if hab != 0:
            hab = hab-1
            turn = turn + 1
            cat = 2
            ca = ca+cat
            timer = 1
        elif hab == 0:
            print('Você não possue mais habilidade')
    elif c != 3:
        print('\033[1;31mApenas o Ladino pode usar essa habilidade\033[m')

def monsterd():
    global dmgm, dice,boost,ca,pv,turn
    if (dice - boost) == 20:
        dmgm*2
        print('\033[1;31mDano Critico\033[m')
        pv = pv-dmgm
    elif (dice - boost) == 1:
        dmgm*0
        print('\033[1;37mErro Critico\033[m')
        sleep(1)
        print('Você pode atacar 2x')
        turn = turn+1
    if ca <= dice and (dice-boost)!=20:
        pv = pv-dmgm
        print('O Monstro Acerta')
    elif ca > dice and (dice-boost)!=1:
        print('O Monstro Errou')
def bossd():
    global dmgm, dice,boost,ca,pv,turn,firem
    if (dice - boost) == 20:
        firem = randint(1,3)
        dmgm*2
        print('\033[1;31mDano Critico\033[m')
        pv = pv-dmgm
    elif (dice - boost) == 1:
        dmgm*0
        print('\033[1;37mErro Critico\033[m')
        sleep(1)
        print('Você pode atacar 2x')
        turn = turn+1
    if ca <= dice and (dice-boost)!=20:
        pv = pv-dmgm
        firem = randint(1,3)
        print('O Boss Acerta')
    elif ca > dice and (dice-boost)!=1:
        print('O Boss Errou')

def monster1():
    global pvm,cam,dmgm,boost,turnm,dice
    pvm = 20
    cam = 15
    boost = 1
    dmgm = randint(1,6)
    dice = randint(1,20)+boost
    monsterd()
def monster2():
    global pvm,cam,dmgm,boost,turnm,dice
    pvm = 25
    cam = 13
    boost = 1
    dmgm = randint(2,7)
    dice = randint(1,20)+boost
    monsterd()
def monster3():
    global pvm,cam,dmgm,boost,turnm,dice
    pvm = 30
    cam = 14
    boost = 0
    dmgm = randint(3,8)+2
    dice = randint(1,20)+boost
    monsterd()
def boss():
    global pvm,cam,dmgm,boost,turnm,dice,option
    option = randint(1,2)
    pvm = 35
    cam = 14
    boost = 0
    dmgm = randint(3,8)
    dice = randint(1,20)+boost
    if option == 1:
        print('O Boss usa as \033[1;33mGarras\033[m')
        monsterd()
    elif option == 2:
        print('O Boss \033[1;31mCospe Fogo\033[m')
        dmgm = randint(2,6)
        bossd()

def firef():
    global fireef,firem,pvm,pv
    if fireef != 0:
        fireef = fireef - 1
        print('\033[1;35mSeu Inimigo Queima\033[m')
        sleep(1)
        pvm = pvm - 1
        print(f'A vida do monstro é {pvm}')
    if firem !=0:
        firem = firem -1
        print('\033[1;35mVocê Queima\033[m')
def icef():
    global iceef,turnm
    if iceef != 0:
        iceef = iceef - 1
        print('\033[1;36mSeu Inimigo Congela\033[m')
        sleep(1)
        turnm = turnm-1
        print('O monstro perde a vez.')

def combat():
    global dead, turn, turnm, iceef, fireef, action, c, itens, equip, esc
    while dead ==0:
        firef()
        icef()
        if turn == 1:
            while turn == 1:
                sleep(1)
                print('\033[1;32m---Seu Turno---\033[m')
                sleep(1)
                print('Você pode ver seu inventario, seus atributos, equipar um item e atacar.')
                if c == 1:
                    print('ou ver seu grimorio.')
                sleep(0.5)
                action = str(input('O que deseja fazer?\n'))
                action = action.lower
                sleep(1)
                if 'inv' in action():
                    print(itens)
                    sleep(1)
                    print('esse é seu inventário')
                    esc = str(input('Deseja equipar ou usar algum item?\n'))
                    esc = esc.lower
                    



    