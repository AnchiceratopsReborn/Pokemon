import time
import os
import re
import asyncio
import random
from poke_env.player import Player
from poke_env.ps_client.account_configuration import AccountConfiguration
from poke_env.ps_client.server_configuration import ShowdownServerConfiguration

class Ceratopsint(Player):
    async def choose_move(self, battle):
        if battle.available_switches:
            return self.create_order(random.choice(battle.available_switches))
        return self.create_order(battle.available_moves[0])

async def main():
    account = AccountConfiguration("Ceratopsint", "Bastiodon4Life!")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    team_path = os.path.join(script_dir, "bss_team.txt")
    with open(team_path) as f:
        bssteam = f.read()

    bot = Ceratopsint(
        battle_format="gen9bssregi",
        team=bssteam,
        account_configuration=account,
        server_configuration=ShowdownServerConfiguration,
        start_timer_on_battle_start=True,
        log_level="INFO",
    )

    print("🕒 Searching for first battle...")
    await bot.ladder(1)

    # Wait for the first battle to start
    while len(bot.battles) == 0:
        await asyncio.sleep(1)

    print("✅ First battle started, beginning 1-hour countdown...")
    start_time = time.time()
    duration_seconds = 60 * 60  # 1 hour

    while time.time() - start_time < duration_seconds:
        await bot.ladder(1)
        while any(not b.finished for b in bot.battles.values()):
            await asyncio.sleep(1)

    print("🏁 Finished battling for 1 hour.")

if __name__ == "__main__":
    asyncio.run(main())
