# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: kkaman <kkaman@student.42.fr>              +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/02/24 17:16:50 by kkaman            #+#    #+#              #
#    Updated: 2026/02/25 17:23:17 by kkaman           ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_recursive():
    day = int(input("Days until harvest: "))

    def recursive(current):
        if current > day:
            print("Harvest time!")
            return
        print("Day ", current)
        recursive(current + 1)
    recursive(1)



