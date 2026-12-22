
from discord.ext import commands



#on definit la/le cog mais pfff là j'en ai marre (fixez mon créateur svp)
class SuggestCogs(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    



async def setup(bot):
    await bot.add_cog(SuggestCogs(bot))