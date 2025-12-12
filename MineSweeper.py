import random
import os
from copy import deepcopy

def minesweeper():
    Tiles={}
    check=deepcopy(Tiles)
    n_tile=[(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

    for l in 'abcdefgh':
        for i in range(1,9):
            k=f'{l}{i}'
            Tiles[k]=' '
            
    tile_list=sorted(list(Tiles.keys()))
    mines={}

    #print(tile_list,'\n')

    w=10
    while w>0:
        j=random.randint(0,63)
        if tile_list[j] not in mines:
            mines[tile_list[j]]='*'
            w-=1
        
    #print(mines,'\n')

    for el in tile_list:
        if el in mines:
            check[el]='*'
        else:
            count=0
            for i in range(8):
                neighbor=f'{chr(ord(el[0]) + n_tile[i][0])}{int(el[1]) + n_tile[i][1]}'
                if neighbor in mines and mines[neighbor] == '*':
                    count+=1
            check[el]=count

    #print(check,'\n')
            
    game_over=False
    flag_count=10
    hit_mine=False

    print('''About the Game:
    1. You are presented with a covered 8x8 grid laden with mines
    2. Different cells have numberings telling you the number of mines around it when uncovered
    3. If you hit a mine you lose
    4. Your goal is to uncover the entire grid
    5. # - Flag, * - Mine 
    ''')


    while True:
        print('  1 2 3 4 5 6 7 8')
        print('a ',end='',sep='')
        ch='b'
        for i in range(64):
            print(Tiles[tile_list[i]],' ',sep='',end='')
            if i==7 or i==15 or i==23 or i==31 or i==39 or i==47 or i==55:
                print('\n',ch,' ',sep='',end='')
                ch=chr(ord(ch)+1)
        print()
        mode=int(input("\n1.Uncover\n2.Flag\nSelect your action: "))
        if mode==1:
            tile=input("Enter the tile you want to uncover: ")
            if tile not in check:
                print("Tile doesn't exist\n\n")
                continue
            print()
            queue=[tile]
            checked=[]
            while queue:
                current_tile=queue.pop(0)
                checked.append(current_tile)
                if check.get(current_tile)==0:
                    Tiles[current_tile]=check[current_tile]
                    for i in range(8):
                        next_t=f'{chr(ord(current_tile[0])+n_tile[i][0])}{int(current_tile[1:])+n_tile[i][1]}'
                        if next_t not in checked and next_t not in queue and next_t in check:
                                queue.append(next_t)
                elif check.get(current_tile)=='*':
                    game_over=True
                    hit_mine==True
                    print("\nYou hit a mine\nGame Over\n")
                    for mine in mines:
                        Tiles[mine]=check[mine]
                    print('  1 2 3 4 5 6 7 8')
                    print('a ',end='',sep='')
                    ch='b'
                    for i in range(64):
                        print(Tiles[tile_list[i]],' ',sep='',end='')
                        if i==7 or i==15 or i==23 or i==31 or i==39 or i==47 or i==55:
                            print('\n',ch,' ',sep='',end='')
                            ch=chr(ord(ch)+1)
                    print()
                    break                 
                else:
                    Tiles[current_tile]=check[current_tile]
        elif mode==2:
            if flag_count<0:
                print("\nYou have no more flags, flag a flag to remove it\n\n")
                continue
            tile=input("Enter the tile you want to flag: ")
            if tile not in check:
                print("Tile doesn't exist")
                continue
            print('you have:',flag_count-1,'flags\n')
            queue=[tile]
            checked=[]
            while queue:
                current_tile=queue.pop(0)
                checked.append(current_tile)
                if Tiles.get(current_tile)!='#':
                    Tiles[current_tile]='#'
                    flag_count-=1
                else:
                    Tiles[current_tile]=' '
                    flag_count+=1
        
        if all(Tiles[t]!=' ' for t in tile_list) and hit_mine!=True:
            game_over=True
            print('  1 2 3 4 5 6 7 8')
            print('a ',end='',sep='')
            ch='b'
            for i in range(64):
                print(Tiles[tile_list[i]],' ',sep='',end='')
                if i==7 or i==15 or i==23 or i==31 or i==39 or i==47 or i==55:
                    print('\n',ch,' ',sep='',end='')
                    ch=chr(ord(ch)+1)
            print("\nAll mines were uncovered!\nYou Won!\n")
                    
        if game_over==True:
            break
        print()

minesweeper()
