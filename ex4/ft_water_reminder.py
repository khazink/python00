# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_water_reminder.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: kkaman <kkaman@student.42.fr>              +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/02/24 17:00:05 by kkaman            #+#    #+#              #
#    Updated: 2026/02/24 17:04:11 by kkaman           ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_water_reminder():
    last = int(input("Days since last watering: "))
    if last > 2 :
        print("Water the plants!")
    else :
        print("Plants are fine")
