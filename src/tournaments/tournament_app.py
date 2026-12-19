import os
import sys
import time

import four_teams_host
import four_teams_seed
import six_teams_host
import six_teams_hybrid
import eight_teams_seed
import nine_teams_host
import nine_teams_host_uneven


simulations = 50000

menu_options = {
    1: 'ALL',
    2: 'NCAA',
    3: 'BWC',
    4: 'CC',
    5: 'EIVA',
    6: 'IVA',
    7: 'MIVA',
    8: 'MPSF',
    9: 'NEC',
    10: 'SIAC',
    11: 'ECC',
    12: 'Exit',
}


def clear():
    os.system('cls')


def print_menu():
    print("VBelo Tournament Projections")
    print(f"Number of Simulations: {simulations}\n")
    for key in menu_options.keys():
        print(key, '--', menu_options[key])


def option1():
    print('\n')
    nine_teams_host.nine_teams_host(simulations,"National")
    print('\n')
    six_teams_host.six_teams_host(simulations,"BWC")
    print('\n')
    six_teams_hybrid.six_teams_hybrid(simulations,"CC")
    print('\n')
    six_teams_host.six_teams_host(simulations,"EIVA")
    print('\n')
    nine_teams_host.nine_teams_host(simulations,"IVA")
    print('\n')
    eight_teams_seed.eight_teams_seed(simulations,"MIVA")
    print('\n')
    nine_teams_host_uneven.nine_teams_host_uneven(simulations,"MPSF")
    print('\n')
    four_teams_seed.four_teams_seed(simulations,"NEC")
    print('\n')
    six_teams_host.six_teams_host(simulations,"SIAC")
    print('\n')
    four_teams_host.four_teams_host(simulations, "ECC")
    print('\n')
    os.system('pause')
    clear()


# National Tournament
def option2():
    print('\n')
    nine_teams_host.nine_teams_host(simulations,"National")
    print('\n')
    os.system('pause')
    clear()


#Big West
def option3():
    print('\n')
    six_teams_host.six_teams_host(simulations,"BWC")
    print('\n')
    os.system('pause')
    clear()


# Conference Carolinas
def option4():
    print('\n')
    six_teams_hybrid.six_teams_hybrid(simulations,"CC")
    print('\n')
    os.system('pause')
    clear()


# EIVA
def option5():
    print('\n')
    six_teams_host.six_teams_host(simulations,"EIVA")
    print('\n')
    os.system('pause')
    clear()


# IVA
def option6():
    print('\n')
    nine_teams_host.nine_teams_host(simulations,"IVA")
    print('\n')
    os.system('pause')
    clear()


#MIVA
def option7():
    print('\n')
    eight_teams_seed.eight_teams_seed(simulations,"MIVA")
    print('\n')
    os.system('pause')
    clear()


#MPSF
def option8():
    print('\n')
    nine_teams_host_uneven.nine_teams_host_uneven(simulations,"MPSF")
    print('\n')
    os.system('pause')
    clear()


# NEC
def option9():
    print('\n')
    four_teams_seed.four_teams_seed(simulations,"NEC")
    print('\n')
    os.system('pause')
    clear()


# SIAC
def option10():
    print('\n')
    six_teams_host.six_teams_host(simulations,"SIAC")
    print('\n')
    os.system('pause')
    clear()


# ECC
def option11():
    print('\n')
    four_teams_host.four_teams_host(simulations,"ECC")
    print('\n')
    os.system('pause')
    clear()


if __name__ == '__main__':
    clear()
    while True:
        print_menu()
        option = ''
        try:
            option = int(input('Enter your choice: '))
        except ValueError:
            print('Wrong input. Please enter a number ...')
        # Check what choice was entered and act accordingly
        if option == 1:
            option1()
        elif option == 2:
            option2()
        elif option == 3:
            option3()
        elif option == 4:
            option4()
        elif option == 5:
            option5()
        elif option == 6:
            option6()
        elif option == 7:
            option7()
        elif option == 8:
            option8()
        elif option == 9:
            option9()
        elif option == 10:
            option10()
        elif option == 11:
            option11()
        elif option == 12:
            print('\n\nGoodbye!')
            time.sleep(3)
            sys.exit()
        else:
            clear()
            print('Invalid option. Please enter a number between 1 and 12.\n\n')
