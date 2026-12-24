import discord
import time
from discord.ext import commands



#on definit la/le cog mais pfff là j'en ai marre (fixez mon créateur svp)
class SpywareCogs(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    @commands.Cog.listener()
    async def on_message_delete(self,message):
        async for entry in message.guild.audit_logs(
                limit=5,
                action=discord.AuditLogAction.message_delete
        ):
            if entry.target.id == message.author.id:
                deleter = entry.user
                guild = message.guild
                logs = guild.get_channel(1581368970429075668)
                channel = message.channel
                timestamp = int(time.time())
                embed = discord.Embed(
                title="🗑️message supprimé",
                description=f"le message: ``{message.content}`` a été supprimé par {deleter} dans <#{channel.id}>",
                colour=0xff0000
            )
                embed.add_field(name="info supplémentaires",
                            value=f"il a été écrit par {message.author} et supprimé il y a <t:{timestamp}:R> ")
                embed.set_author(name="suppression de messages",
                                 icon_url="python start.py")
                await logs.send(embed=embed)





async def setup(bot):
    await bot.add_cog(SpywareCogs(bot))
