# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_seed_inventory.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: kkaman <kkaman@student.42.fr>              +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/02/25 17:34:06 by kkaman            #+#    #+#              #
#    Updated: 2026/02/25 18:09:12 by kkaman           ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str)->None:
    seed_type = seed_type.capitalize()
    if unit == "packets":
        print(seed_type, "seeds: ", quantity, "packets available")
    elif unit == "grams":
        print(seed_type, "seeds: ", quantity, "grams total")
    elif unit == "area":
        print(seed_type, "seeds: covers", quantity, "square meters")
    else:
        print("unknown unit enter")

