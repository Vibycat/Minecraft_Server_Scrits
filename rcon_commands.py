from mcrcon import MCRcon as mcr
import time
import player_list
import random


# Loading Armor sets from a json file

def load_armor_sets(file_path: str) -> dict:
    """Load armor set data from a JSON file."""
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def find_armor_set(data: dict, set_name: str) -> dict | None:
    """Find a specific armor set by its set_name."""
    for armor_set in data.get("armor_sets", []):
        if armor_set.get("set_name", "").lower() == set_name.lower():
            return armor_set
    return None


def build_enchantments_component(enchantments: list[dict]) -> str:
    """
    Build the Minecraft enchantments component string.

    Output example:
    minecraft:enchantments={levels:{"minecraft:unbreaking":1,"minecraft:mending":1}}
    """
    if not enchantments:
        return ""

    enchant_parts = []
    for enchant in enchantments:
        enchant_id = enchant["id"]
        enchant_level = enchant["level"]
        enchant_parts.append(f'"{enchant_id}":{enchant_level}')

    joined = ",".join(enchant_parts)
    return f'minecraft:enchantments={{levels:{{{joined}}}}}'


def build_custom_name_component(display_name: str) -> str:
    """
    Build the Minecraft custom name component.

    Output example:
    minecraft:custom_name='{"text":"Vanguard Helm","italic":false}'
    """
    safe_name = display_name.replace('"', '\\"')
    return f'minecraft:custom_name=\'{{"text":"{safe_name}","italic":false}}\''


def build_give_command(player_name: str, piece_data: dict) -> str:
    """Build a /give command for one armor piece."""
    item_id = piece_data["item"]
    display_name = piece_data.get("display_name", item_id)
    enchantments = piece_data.get("enchantments", [])

    components = [
        build_custom_name_component(display_name)
    ]

    enchantment_component = build_enchantments_component(enchantments)
    if enchantment_component:
        components.append(enchantment_component)

    component_string = ",".join(components)

    return f"give {player_name} {item_id}[{component_string}] 1"


def give_armor_set(player_name: str, armor_set: dict) -> None:
    """Send all armor pieces in a set to a player through RCON."""
    pieces = armor_set.get("pieces", {})

    piece_order = ["helmet", "chestplate", "leggings", "boots"]

    with MCRcon(RCON_HOST, RCON_PASSWORD, port=RCON_PORT) as mcr:
        for piece_name in piece_order:
            if piece_name not in pieces:
                continue

            command = build_give_command(player_name, pieces[piece_name])
            print(f"Sending: {command}")
            response = mcr.command(command)
            print(f"Response: {response}")
            

# _____General Commands_____

# Welcome player to MeowCraft
def welcome_msg(mcr):
    msg = "Hello and welcome to MeowCraft! If you need anything while playing on the server, please reach out to VibyCat (Server owner). Enjoy your stay! :)"
    resp = mcr.command(f"say {msg}")
    print(resp)

# Give welcome pack to player
def give_welcome_pack(mcr):

    # Vanilla Items 
    target= "@p"
    mcr.command(f"say Giving {target} welcome pack...")
    mcr.command(f"give {target} minecraft:iron_helmet 1") # Iron Helmet
    mcr.command(f"give {target} minecraft:iron_chestplate 1") # Iron Chestplate
    mcr.command(f"give {target} minecraft:iron_leggings 1") # Iron Leggings
    mcr.command(f"give {target} minecraft:iron_boots 1") # Iron Boots
    mcr.command(f"give {target} minecraft:black_bed 1") # Bed
    mcr.command(f"give {target} minecraft:cooked_steak 64") # Cooked Steak
    mcr.command(f"give {target} minecraft:compass 1") # Compass
    mcr.command(f"give {target} minecraft:clock 1") # Clock
    mcr.command(f"give {target} minecraft:oak_boat 1") # Oak_Boat
    mcr.command(f"give {target} minecraft:oak_logs 64") # Oak Logs
    mcr.command(f"give {target} minecraft:stone_axe 1") # Stone Axe
    mcr.command(f"give {target} minecraft:stone_pickaxe 1") # Stone Pickaxe
    mcr.command(f"give {target} minecraft:stone_sword 1") # Stone Sword
    mcr.command(f"give {target} minecraft:stone_hoe") # Stone Hoe
    mcr.command(f"give {target} minecraft:stone_shovel 1") # Stone Shovel
    mcr.command(f"give {target} minecraft:bucket 2") # Bucket
    mcr.command(f"give {target} minecraft:torch 64") # Torches
    mcr.command(f"give {target} minecraft:crafting_table 1") # Crafting Table
    mcr.command(f"give {target} minecraft:furnace 1") # Furnace
    # Modded Items
    mcr.command(f"give {target} sophisticatedbackpacks:iron_backpack 1")

# Teleport all players to Vibycat
def tp_all_to_viby(mcr):
    mcr.command("say Teleporting all players to Vibycat's location in 10s")
    time.sleep(5)
    mcr.command("say Teleporting all players to Vibycat's location in 5s")
    time.sleep(4)
    mcr.command("say Teleporting all players to Vibycat's location...")
    time.sleep(1)
    mcr.command("tp @a VibyCat")

 
def teleport_player(player,x , y ,z):
    """
        Teleports target player to the proved location
        Perameters: 
            Accepts: (str: Player) for targeted player 
            Accepts: (int: x) for X cartesian position 
            Accepts: (int: Y) for Y cartesian position 
            Accepts: (int: Z) for Z cartesian postion
    """
    mcr.command("Teleporting {player} to {x},{y},{z}")
    mcr.command("tp {player} {x} ~ {y} ~ {z}")
    


# Teleport all players to Spawn 
def tp_all_to_spawn(mcr):
    mcr.command("say Teleporting all players to spawn location in 10s")
    time.sleep(5)
    mcr.command("say Teleporting all players to spawn location in 5s")
    time.sleep(4)
    mcr.command("say Teleporting all players to spawn location...")
    time.sleep(1)
    mcr.command("tp @a spawn")

# Shutdown warning 5 minutes 
def server_shutdown_warning_5min(mcr):
    mcr.command("say The server will be shutting down in 5 min, please get to a safe place.")

# Shutdown warning 1 minute
def server_shutdown_warning_1min(mcr):
    mcr.command("say The server will be shutting down in 1 min, please get to a safe place")

# Shutdown message 
def shutdown_msg(mcr):
    mcr.command("say The server is shutting down now. Goodbye.")
    time.sleep(5)

# Random Loot Roll (Choose a random player and loot)
def loot_roll(mcr):
    import random
    print("loot_roll function called")
    mcr.command("say Rolling for random loot...")
    random_number= random.randint(1,10) 

    # Rolling for Cobblestone
    if random_number == 1:
        cobblestone = random.randint(10,32)
        print("Giving player {cobblestone}x cobblestone.")
        mcr.command(f"give @r minecraft:cobblestone {cobblestone}")
        mcr.command(f"say Congratulations @r, you have won {cobblestone}x Cobblestone!")
    
    # Rolling for Cooked Beef
    elif random_number == 2:
        cooked_beef = random.randint(5,25)
        print("Giving player {cooked_beef}x Cooked Beef.")
        mcr.command(f"give @r minecraft:cooked_beef {cooked_beef}")
        mcr.command(f"say Congratulations @r, you have won {cooked_beef}x Cooked Beef!")
    
    # Rolling for Oak Logs
    elif random_number == 3:
        oak_logs = random.randint(5,32)
        print("Giving player {oak_logs}x Oak Log(s).")
        mcr.command(f"give @r minecraft:oak_logs {oak_logs}")
        mcr.command(f"say Congratulations @r, you have won {oak_logs}x Oak Log(s)!")

    # Rolling for Apple 
    elif random_number == 4:
        apple = random.randint(10,32)
        print("Giving player {apple}x Apple(s).")
        mcr.command(f"give @r minecraft:apple {apple}")
        mcr.command(f"say Congratulations @r, you have won {apple}x Apple(s)!")
    
    # Rolling for Stone Pickaxe
    elif random_number == 5:
        stone_pickaxe = 1
        print("Giving player {stone_pickaxe}x Stone Pickaxe.")
        mcr.command(f"give @r minecraft:stone_pickaxe {stone_pickaxe}")
        mcr.command(f"say Congratulations @r, you have won {stone_pickaxe}x Stone Pickaxe!")
    
    # Rolling for Emerald
    elif random_number == 6:
        emerald = random.randint(1,10)
        print("Giving player {emerald}x Emerald(s).")
        mcr.command(f"give @r minecraft:emerald {emerald}")
        mcr.command(f"say Congratulations @r, you have won {emerald}x Emerald(s)!")

    # Rolling for Obsidian
    elif random_number == 7:
        obsidian = random.randint(1,5)
        print("Giving player {obsidian}x Obsidian.")
        mcr.command(f"give @r minecraft:obsidian {obsidian}")
        mcr.command(f"say Congratulations @r, you have won {obsidian}x Obsidian!")

    # Rolling for Ender Pearl
    elif random_number == 8:
        ender_pearl = random.randint(1,3)
        print("Giving player {ender_pearl}x Ender Pearl(s).")
        mcr.command(f"give @r minecraft:ender_pearl {ender_pearl}")
        mcr.command(f"say Congratulations @r, you have won {ender_pearl}x Ender Pearl(s)!")

    # Rolling for Blaze Rod
    elif random_number == 9:
        blaze_rod = random.randint(1,3)
        print("Giving player {blaze_rod}x Blaze Rod(s).")
        mcr.command(f"give @r minecraft:blaze_rod {blaze_rod}")
        mcr.command(f"say Congratulations @r, you have won {blaze_rod}x Blaze Rod(s)!")

    elif random_number == 10:
        iron_armor_set = random.randint(1,5)
        # Choose a random piece of iron armor or shield
        if iron_armor_set ==1:
            print("Giving player {iron_armor_set}x Iron Helmet.")
            mcr.command(f"give @r minecraft:iron_helmet 1")
            mcr.command(f"say Congratulations @r, you have won {iron_armor_set}x Iron Helmet!")
        elif iron_armor_set ==2:
            print("Giving player {iron_armor_set}x Iron Chestplate.")
            mcr.command(f"give @r minecraft:iron_chestplate 1")
            mcr.command(f"say Congratulations @r, you have won {iron_armor_set}x Iron Chestplate!")
        elif iron_armor_set ==3:
            print("Giving player {iron_armor_set}x Iron Leggings.")
            mcr.command(f"give @r minecraft:iron_leggings 1")
            mcr.command(f"say Congratulations @r, you have won {iron_armor_set}x Iron Leggings!")        
        elif iron_armor_set ==4:
            print("Giving player {iron_armor_set}x Iron Boots.")
            mcr.command(f"give @r minecraft:iron_boots 1")
            mcr.command(f"say Congratulations @r, you have won {iron_armor_set}x Iron Boots!")
        elif iron_armor_set ==5:
            print("fGiving player {iron_armor_set}x shield.")
            mcr.command(f"give @r minecraft:shield 1")
            mcr.command(f"say Congratulations @r, you have won {iron_armor_set}x Shield!")
    else:
        print("Error: Random number out of range.")

# Random Loot Roll (Choose a random player and Elite loot)
def vip_loot_roll(mcr):
    import random
    print("loot_roll function called")
    mcr.command("say Rolling for random Elite loot...")
    random_number= random.randint(1,10) 

    # Rolling for Diamond
    if random_number == 1:
        diamond = random.randint(3,10)
        print("Giving player {diamond}x Diamond(s).")
        mcr.command(f"give @r minecraft:diamond {diamond}")
        mcr.command(f"say Congratulations @r, you have won {diamond}x Diamond(s)!")
    
    # Rolling for Iron Ingots 
    elif random_number == 2:
        iron_ingot = random.randint(10,32)
        print("Giving player {iron_ingot}x Iron Ingot(s).")
        mcr.command(f"give @r minecraft:iron_ingot {iron_ingot}")
        mcr.command(f"say Congratulations @r, you have won {iron_ingot}x Iron Ingot(s)!")

    # Rolling for Gold Ingots
    elif random_number == 3:
        gold_ingot = random.randint(3,15)
        print("Giving player {gold_ingot}x Gold Ingot(s).")
        mcr.command(f"give @r minecraft:gold_ingot {gold_ingot}")
        mcr.command(f"say Congratulations @r, you have won {gold_ingot}x Gold Ingot(s)!")

    # Rolling for Cooked Beef 
    elif random_number == 4:
        cooked_beef = random.randint(10,64)
        print(f"Giving player {cooked_beef}x Cooked Beef.")
        mcr.command(f"give @r minecraft:cooked_beef {cooked_beef}")
        mcr.command(f"say Congratulations @r, you have won {cooked_beef}x Cooked Beef!")
    
    # Rolling for Enchanted Golden Apple
    elif random_number == 5:
        enchanted_golden_apple = 1
        print(f"Giving player {enchanted_golden_apple}x Enchanted Golden Apple(s).")
        mcr.command(f"give @r minecraft:enchanted_golden_apple {enchanted_golden_apple}")
        mcr.command(f"say Congratulations @r, you have won {enchanted_golden_apple}x Enchanted Golden Apple(s)!")
    
     # Rolling for Wither Skeleton Skull
    elif random_number == 6:
        ws_skull = 1
        print(f"Giving player {ws_skull}x Elytra.")
        mcr.command(f"give @r minecraft:wither_skeleton_skull {ws_skull}")
        mcr.command(f"say Congratulations @r, you have won {ws_skull}x Elytra!")

    # Rolling for Nether Star
    elif random_number == 7:
        nether_star = 1
        print(f"Giving player {nether_star}x Nether Star.")
        mcr.command(f"give @r minecraft:nether_star {nether_star}")
        mcr.command(f"say Congratulations @r, you have won {nether_star}x Nether Star!")

    # Rolling for Totem of Undying
    elif random_number == 8:
        totem_of_undying = 1
        print("Giving player {totem_of_undying}x Totem of Undying.")
        mcr.command(f"give @r minecraft:totem_of_undying {totem_of_undying}")
        mcr.command(f"say Congratulations @r, you have won {totem_of_undying}x Totem of Undying!")

    # Rolling for Enchanted Book
    elif random_number == 9:
        enchanted_book = 1
        print("Giving player {enchanted_book}x Enchanted Book.")
        mcr.command(f"give @r minecraft:enchanted_book {enchanted_book}")
        mcr.command(f"say Congratulations @r, you have won {enchanted_book}x Enchanted Book!")

    elif random_number == 10:
        diamond_armor = 1
        print("Giving player {diamond_armor}x Full Set of Diamond Armor.")
        mcr.command(f"give @r minecraft:diamond_helmet 1")
        mcr.command(f"give @r minecraft:diamond_chestplate 1")
        mcr.command(f"give @r minecraft:diamond_leggings 1")
        mcr.command(f"give @r minecraft:diamond_boots 1")
        mcr.command(f"say Congratulations @r, you have won {diamond_armor}x Full Set of Diamond Armor!")
    else:
        print("Error: Random number out of range.")

# Set time to day 
def time_day():
    print("Setting time to day...")
    mcr.command("time set day")

# set time to night
def time_night():
    print("Setting time to night..")
    mcr.command("time set night")


#_____Player-Specific Commands_____

#__Kill Commands__

# Kill owner
def kill_owner(mcr):
    mcr.command(f"kill {player_list.owner}")

# Kill VIP
def kill_vip(mcr):
    mcr.command(f"kill {player_list.vip}")

# Kill Mod1
def kill_mod1(mcr):
    mcr.command(f"kill {player_list.mod1}")

# Kill Mod2
def kill_mod2(mcr):
    mcr.command(f"kill {player_list.mod2}")

# Kill Player1
def kill_player1(mcr):
    mcr.command(f"kill {player_list.player1}")

# Kill Player2
def kill_player2(mcr):
    mcr.command(f"kill {player_list.player2}")

# Kill Player3
def kill_player3(mcr):
    mcr.command(f"kill {player_list.player3}")

# Heal All Players 
def heal_all_players(mcr):
    mcr.command("effect give @a minecraft:instant_health 1 1 true")
    mcr.command("say All players have been healed.")

# Death Roll 
def death_roll(mcr):
    import random
    print("death_roll function called")
    mcr.command("say Rolling for death...")
    mcr.command("say Any player can die...")
    mcr.command ("say Good luck...")
    mcr.command("kill @r")
    mcr.command("say Bad luck @r, you have been killed.")


# __Inventory Commands__ 

# See vip inventory
def invsee_vip(mcr,):
    resp = mcr.command(f"invsee {player_list.vip}")
    print(resp)

# See Mod 1  inventory
def invsee_mod1(mcr):
    resp = mcr.command(f"invsee {player_list.mod1}")
    print(resp)
    
# See Mod 2 inventory
def invsee_mod2(mcr):
    resp = mcr.command(f"invsee {player_list.mod2}")
    print(resp)
    
# See Player 1  inventory
def invsee_player1(mcr):
    resp = mcr.command(f"invsee {player_list.player1}")
    print(resp)
    
# See Player 2  inventory
def invsee_player2(mcr):
    resp = mcr.command(f"invsee {player_list.player2}")
    print(resp)

# See Player 3  inventory
def invsee_player3(mcr):
    resp = mcr.command(f"invsee {player_list.player3}")
    print(resp)

# See Player 4  inventory
def invsee_player4(mcr):
    resp = mcr.command(f"invsee {player_list.player4}")
    print(resp)

# See Player 5  inventory
def invsee_player5(mcr):
    resp = mcr.command(f"invsee {player_list.player5}")
    print(resp)

#__ Extra Claim Commands__ 

# Give extra claim to VIP (10)
def extra_claim_vip(mcr):
    print(f"Giving extra claim blocks to {player_list.vip}")
    mcr.command(f"claimblocks add {player_list.vip} 10")
    mcr.command(f"say Given 10 extra claim blocks to {player_list.vip}")

# Give extra claim to Mod 1 (10)
def extra_claim_vip(mcr):
    print(f"Giving extra claim blocks to {player_list.mod1}")
    mcr.command(f"claimblocks add {player_list.mod1} 10")
    mcr.command(f"say Given 10 extra claim blocks to {player_list.mod1}")

# Give extra claim to Mod 2 (10)
def extra_claim_vip(mcr):
    print(f"Giving extra claim blocks to {player_list.mod2}")
    mcr.command(f"claimblocks add {player_list.mod2} 10")
    mcr.command(f"say Given 10 extra claim blocks to {player_list.mod2}")

# Give extra claim to Player 1 (10)
def extra_claim_vip(mcr):
    print(f"Giving extra claim blocks to {player_list.player1}")
    mcr.command(f"claimblocks add {player_list.player1} 10")
    mcr.command(f"say Given 10 extra claim blocks to {player_list.player1}")

# Give extra claim to Player 2 (10)
def extra_claim_vip(mcr):
    print(f"Giving extra claim blocks to {player_list.player2}")
    mcr.command(f"claimblocks add {player_list.player2} 10")
    mcr.command(f"say Given 10 extra claim blocks to {player_list.player2}")

# Give extra claim to Player 3 (10)
def extra_claim_vip(mcr):
    print(f"Giving extra claim blocks to {player_list.player3}")
    mcr.command(f"claimblocks add {player_list.player3} 10")
    mcr.command(f"say Given 10 extra claim blocks to {player_list.player3}")
    
# Give extra claim to Player 4 (10)
def extra_claim_vip(mcr):
    print(f"Giving extra claim blocks to {player_list.player4}")
    mcr.command(f"claimblocks add {player_list.player4} 10")
    mcr.command(f"say Given 10 extra claim blocks to {player_list.player4}")
    
# Give extra claim to Player 5 (10)
def extra_claim_vip(mcr):
    print(f"Giving extra claim blocks to {player_list.player4}")
    mcr.command(f"claimblocks add {player_list.player4} 10")
    mcr.command(f"say Given 10 extra claim blocks to {player_list.player4}")

# __Unstuck Commands__

# Unstuck VIP
def unstuck_vip(mcr):
    print(f"Teleporting {player_list.vip} to spawn to unstuck them.")
    mcr.command(f"cu unstuck {player_list.vip}")
    mcr.command(f"say Teleported {player_list.vip} to spawn to unstuck them.")

# Unstuck Mod 1 
def unstuck_mod1(mcr):
    print(f"Teleporting {player_list.mod1} to spawn to unstuck them.")
    mcr.command(f"cu unstuck {player_list.mod1}")
    mcr.command(f"say Teleported {player_list.mod1} to spawn to unstuck them.")

# Unstuck Mod 2
def unstuck_mod2(mcr):
    print(f"Teleporting {player_list.mod2} to spawn to unstuck them.")
    mcr.command(f"cu unstuck {player_list.mod2}")
    mcr.command(f"say Teleported {player_list.mod2} to spawn to unstuck them.")

# Unstuck Player 1
def unstuck_player1(mcr):
    print(f"Teleporting {player_list.player1} to spawn to unstuck them.")
    mcr.command(f"cu unstuck {player_list.player1}")
    mcr.command(f"say Teleported {player_list.player1} to spawn to unstuck them.")

# Unstuck Player 2
def unstuck_player2(mcr):
    print(f"Teleporting {player_list.player2} to spawn to unstuck them.")
    mcr.command(f"cu unstuck {player_list.player2}")
    mcr.command(f"say Teleported {player_list.player2} to spawn to unstuck them.")

# Unstuck Player 3
def unstuck_player3(mcr):
    print(f"Teleporting {player_list.player3} to spawn to unstuck them.")
    mcr.command(f"cu unstuck {player_list.player3}")
    mcr.command(f"say Teleported {player_list.player3} to spawn to unstuck them.")

# Unstuck Player 4
def unstuck_player1(mcr):
    print(f"Teleporting {player_list.player4} to spawn to unstuck them.")
    mcr.command(f"cu unstuck {player_list.player4}")
    mcr.command(f"say Teleported {player_list.player4} to spawn to unstuck them.")

# Unstuck Player 5
def unstuck_player5(mcr):
    print(f"Teleporting {player_list.player5} to spawn to unstuck them.")
    mcr.command(f"cu unstuck {player_list.player5}")
    mcr.command(f"say Teleported {player_list.player5} to spawn to unstuck them.")


#__ World Commands__ 

# Spawn Random Mob
def spawn_random_mob(mcr):
    mob_choice = random.randint (1,10)

    if mob_choice == 1:
        mcr.command("summon minecraft:cow ~ ~ ~")
        mcr.command("say A random Cow has been spawned!")
    
    elif mob_choice == 2:
        mcr.command("summon minecraft:pig ~ ~ ~")
        mcr.command("say A random Pig has been spawned!")

    elif mob_choice == 3:
        mcr.command("summon minecraft:sheep ~ ~ ~")
        mcr.command("say A random Sheep has been spawned!")
    
    elif mob_choice == 4:
        mcr.command("summon minecraft:chicken ~ ~ ~")
        mcr.command("say A random Chicken has been spawned!")

    elif mob_choice == 5:
        mcr.command("summon minecraft:zombie ~ ~ ~")
        mcr.command("say A random Zombie has been spawned!")

    elif mob_choice == 6:
        mcr.command("summon minecraft:skeleton ~ ~ ~")
        mcr.command("say A random Skeleton has been spawned!")

    elif mob_choice == 7:
        mcr.command("summon minecraft:creeper ~ ~ ~")
        mcr.command("say A random Creeper has been spawned!")

    elif mob_choice == 8:
        mcr.command("summon minecraft:spider ~ ~ ~")
        mcr.command("say A random Spider has been spawned!")

    elif mob_choice == 9:
        mcr.command("summon minecraft:enderman ~ ~ ~")
        mcr.command("say A random Enderman has been spawned!")

    elif mob_choice == 10:
        mcr.command("summon minecraft:wolf ~ ~ ~")
        mcr.command("say A random Wolf has been spawned!")

    else:
        print("Error: Random number out of range.")

# Spawn Random Passive Mob
def spawn_random_hostile_mob(mcr):
    mob_choice = random.randint (1,5)

    if mob_choice == 1:
        mcr.command("summon minecraft:zombie ~ ~ ~")
        mcr.command("say A random Zombie has been spawned!")

    elif mob_choice == 2:
        mcr.command("summon minecraft:skeleton ~ ~ ~")
        mcr.command("say A random Skeleton has been spawned!")

    elif mob_choice == 3:
        mcr.command("summon minecraft:creeper ~ ~ ~")
        mcr.command("say A random Creeper has been spawned!")

    elif mob_choice == 4:
        mcr.command("summon minecraft:spider ~ ~ ~")
        mcr.command("say A random Spider has been spawned!")

    elif mob_choice == 5:
        mcr.command("summon minecraft:enderman ~ ~ ~")
        mcr.command("say A random Enderman has been spawned!")

    else:
        print("Error: Random number out of range.")

# Spawn Random Passive Mob
def spawn_random_passive_mob(mcr):
    mob_choice = random.randint (1,5)

    if mob_choice == 1:
        mcr.command("summon minecraft:cow ~ ~ ~")
        mcr.command("say A random Cow has been spawned!")
    
    elif mob_choice == 2:
        mcr.command("summon minecraft:pig ~ ~ ~")
        mcr.command("say A random Pig has been spawned!")

    elif mob_choice == 3:
        mcr.command("summon minecraft:sheep ~ ~ ~")
        mcr.command("say A random Sheep has been spawned!")
    
    elif mob_choice == 4:
        mcr.command("summon minecraft:chicken ~ ~ ~")
        mcr.command("say A random Chicken has been spawned!")

    elif mob_choice == 5:
        mcr.command("summon minecraft:wolf ~ ~ ~")
        mcr.command("say A random Wolf has been spawned!")

    else:
        print("Error: Random number out of range.")

# Set time to day
def time_set_day(mcr):
    print("Setting time to day...")
    mcr.command("time set day")

# Set time to night
def time_set_night(mcr):
    print("Setting time to night..")
    mcr.command("time set night")
