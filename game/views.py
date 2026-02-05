# from django.shortcuts import render
# from .logic import generate_board, mark_number, count_completed_lines, bingo_letters
# import random

# def bingo_game(request):
#     if 'player_board' not in request.session:
#         request.session['player_board'] = generate_board()
#         request.session['computer_board'] = generate_board()
#         request.session['player_lines'] = 0
#         request.session['computer_lines'] = 0
#         request.session['used_numbers'] = []

#     player_board = request.session['player_board']
#     computer_board = request.session['computer_board']
#     used_numbers = request.session['used_numbers']

#     winner = None

#     if request.method == 'POST':
#         selected = int(request.POST.get('number'))

#         if selected not in used_numbers:
#             used_numbers.append(selected)

#             # Cut number on both boards
#             mark_number(player_board, selected)
#             mark_number(computer_board, selected)

#             # Computer move
#             remaining = [n for n in range(1, 26) if n not in used_numbers]
#             if remaining:
#                 comp_choice = random.choice(remaining)
#                 used_numbers.append(comp_choice)
#                 mark_number(player_board, comp_choice)
#                 mark_number(computer_board, comp_choice)

#             # Count lines
#             request.session['player_lines'] = count_completed_lines(player_board)
#             request.session['computer_lines'] = count_completed_lines(computer_board)

#             # Check winner
#             if request.session['player_lines'] >= 5:
#                 winner = "Player Wins 🎉"
#             elif request.session['computer_lines'] >= 5:
#                 winner = "Computer Wins 🤖"

#     context = {
#         'player_board': player_board,
#         'computer_board': computer_board,
#         'player_bingo': bingo_letters(request.session['player_lines']),
#         'computer_bingo': bingo_letters(request.session['computer_lines']),
#         'winner': winner
#     }

#     return render(request, 'game/board.html', context)


from django.shortcuts import render, redirect
from .logic import generate_board, mark_number, count_completed_lines, bingo_letters
import random

def bingo_game(request):
    # Handle reset
    if request.method == 'POST' and 'reset' in request.POST:
        request.session.flush()  # Clear all session data
        return redirect('bingo')  # Reload the page with fresh board

    # Initialize session if not exists
    if 'player_board' not in request.session:
        request.session['player_board'] = generate_board()
        request.session['computer_board'] = generate_board()
        request.session['player_lines'] = 0
        request.session['computer_lines'] = 0
        request.session['used_numbers'] = []

    player_board = request.session['player_board']
    computer_board = request.session['computer_board']
    used_numbers = request.session['used_numbers']

    winner = None

    if request.method == 'POST' and 'number' in request.POST:
        selected = int(request.POST.get('number'))

        if selected not in used_numbers:
            used_numbers.append(selected)

            # Cut number on both boards
            mark_number(player_board, selected)
            mark_number(computer_board, selected)

            # Computer move
            remaining = [n for n in range(1, 26) if n not in used_numbers]
            if remaining:
                comp_choice = random.choice(remaining)
                used_numbers.append(comp_choice)
                mark_number(player_board, comp_choice)
                mark_number(computer_board, comp_choice)

            # Count lines
            request.session['player_lines'] = count_completed_lines(player_board)
            request.session['computer_lines'] = count_completed_lines(computer_board)

            # Check winner
            if request.session['player_lines'] >= 5:
                winner = "Player Wins 🎉"
            elif request.session['computer_lines'] >= 5:
                winner = "Computer Wins 🤖"

    context = {
        'player_board': player_board,
        'computer_board': computer_board,
        'player_bingo': bingo_letters(request.session['player_lines']),
        'computer_bingo': bingo_letters(request.session['computer_lines']),
        'winner': winner
    }

    return render(request, 'game/board.html', context)
