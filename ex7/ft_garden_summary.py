# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_garden_summary.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: kkaman <kkaman@student.42.fr>              +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/02/25 17:28:52 by kkaman            #+#    #+#              #
#    Updated: 2026/02/25 17:33:29 by kkaman           ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_garden_summary():
    name = input("Enter garden name: ")
    plants = int(input("Enter number of plants: "))
    print("Garden:", name)
    print("Plants:", plants)
    print("Status: Growing well!")
