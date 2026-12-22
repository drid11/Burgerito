from discord.ext import commands
import discord
import re
from discord.ext.commands import bot


#on definit la/le cog mais pfff là j'en ai marre (fixez mon créateur svp)
class ReglesCogs(commands.Cog):
    def __init__(self, bot):
        self.bot = bot


    #premier embed de regles "regles générales"
    @commands.command(name="reglesactualize")
    async def reglesactualize(self,ctx):
        channel = ctx.channel.id

        if channel == 1536991563350278156 or 1579535368284405942 : #check si c'est dans le channel de test ou celui des regles
         IS_COMPONENTS_V2 = 1 << 15  # 32768
         #on definit l'embed
         components = [
            {
                "type": 17,
                "components": [
                    {
                        "type": 12,
                        "items": [
                            {
                                "media": {
                                    "url": "https://cdn.discordapp.com/attachments/1536991563350278156/1579126409375256646/regles.png?ex=6b16b392&is=6b156212&hm=fab0a3c7bea46da4fbf568c32b3463231d2ca58f62ce0b8c196db40d916a0c76&"
                                }
                            }
                        ]
                    },
                    {
                        "type": 14,
                        "divider": True,
                        "spacing": 1
                    },
                    {
                        "type": 10,
                        "content": "# règles sur le contenu de vos messages\n\n> vos messages ne doivent ni contenir de contenu choquant  (nsfw,gore,sexuel,etc...) est **formellement interdit**. Toute insulte,toute forme de harcèlement, incitation a la haine , au terrorisme , a la pédophilie, etc... est **aussi prohibé**. Pas de pings inutiles pas de spam mentions. le ping @everyone et @here est **interdit**. Les discussions sur des sujets sensibles sont interdites (religion,politique,**ia**). chacun de vos messages doit rester respectueux envers les autres.Vos messages ne doivent pas faire la pub ni ne doivent contenir une arnaque.Vous êtes dans l'interdiction absolue de ping quelqu'un avec le rôle <@&1579918513890664561>\n- Tout message ne respectant pas ces règles sera directement supprimé par la modération"
                    },
                    {
                        "type": 14,
                        "divider": True,
                        "spacing": 1
                    },
                    {
                        "type": 10,
                        "content": "# règles sur les photos,dessins et créations des membres\n> la réutilisation des photos,dessins et créations des membres est interdite,sauf accord du créateur pour que vous puissiez réutiliser sa création,il est possible **d'ouvrir un ticket contre vous** ou que vous vous fassiez sanctionner.Il est aussi interdit de s'approprier le travail d'un autre."
                    }
                ]
            }
        ]
         #jpense vous avez compris mais en gros ici on envoie un joli embed de regles =)
         await self.bot.http.send_message(
            ctx.channel.id,
            params=discord.http.MultipartParameters(
                payload={"flags": IS_COMPONENTS_V2, "components": components},
                multipart=None,
                files=None,
            ),
        )
        else:
            await ctx.reply('pas le bon salon, je suis pas content !!!!!!!! tu remplis ma console d\'erreurs ;-;')# j'arrive pas a le mettre en ephemere x)

    @commands.command(name="reglesia") #2eme embed
    async def reglesia(self,ctx):
        channel = ctx.channel.id
        if channel == 1536991563350278156 or 1579535368284405942:
         components = [
            {
                "type": 17,
                "components": [
                    {
                        "type": 12,
                        "items": [
                            {
                                "media": {
                                    "url": "https://cdn.discordapp.com/attachments/1536991563350278156/1579920787219939509/regles2.png?ex=6b199765&is=6b1845e5&hm=fb624febef563195b7e113c742f7d38711d9a2774c63595d7e253b13887c5dd9&"
                                }
                            }
                        ]
                    },
                    {
                        "type": 14,
                        "divider": True,
                        "spacing": 1
                    },
                    {
                        "type": 10,
                        "content": "# utilisation de l'intelligence artificielle (IA)\n\n> nous estimons que l'IA n'a pas sa place sur le serveur,celui ci étant un espace toute création,image ou encore texte généré par IA se fera immédiatement supprimer, nous ne vous empêchons pas de l'utiliser, ci dessous les usages tolérés :\n## utilisation autorisées:\n\n✅ faire des recherches pour vous a condition que que les sources soient vérifiées \n✅ vous résumer un long document et vous aider a extraire l'essentiel\n✅ vous expliquer quelque chose (a condition que les sources soient vérifiées )\n✅ vous aider a comprendre \n✅ corriger vos fautes \n## utilisations prohibées:\n\n❌ générer ou trouver une image IA et la poster ici \n❌ faire des recherches a votre place (sources non vérifiées)\n❌ copier coller un texte sans rien comprendre \n❌ laisser l’ia répondre a votre place\n"
                    }
                ]
            }
        ]
         IS_COMPONENTS_V2 = 1 << 15  # 32768
         await self.bot.http.send_message(
            ctx.channel.id,
            params=discord.http.MultipartParameters(
                payload={"flags": IS_COMPONENTS_V2, "components": components},
                multipart=None,
                files=None,
            ),
        )
        else:
         await ctx.reply('pas le bon salon, je suis pas content !!!!!!!! tu remplis ma console d\'erreurs ;-;')

    @commands.command(name="reglesmodo")#3eme embed
    async def reglesmodo(self,ctx):
        channel = ctx.channel.id
        if channel == 1536991563350278156 or 1579535368284405942:
         components = [
            {
                "type": 17,

                "components": [
                    {
                        "type": 12,
                        "items": [
                            {
                                "media": {
                                    "url": "https://cdn.discordapp.com/attachments/1536991563350278156/1580278870127550464/regles3.png?ex=6b1ae4e2&is=6b199362&hm=9040bf3bc72c4b0a852a3f585cd73b23ff4aef4272ddd841a8ee1508c4471595&"
                                }
                            }
                        ]
                    },
                    {
                        "type": 14,
                        "divider": True,
                        "spacing": 1
                    },
                    {
                        "type": 10,
                        "content": "# A. Sanctions\n\n> si votre message ne respecte pas les règles de ce discord, vous pourriez en etre sanctionné,pour cela nous avons plusieurs sanctions\n## 1. le warn(avertissement) :\n- au bout de 5warns un time out de 1j\n- au bout de 10 un time out de 7j\n- au bout de 25 un kick\n- au bout de 30 un ban perm\n## 2. le mute/ Time Out (TO):\n- petite infraction : 1j de mute\n- infraction moyenne: 7j de mute\n## 3.le ban et le softban(kick):\n- grosses infractions/infractions répétées: kick/ban 7j\n- grosses infractions répétées/raid: ban permanent\n- under TO (-de15ans): ban avec possibilités de se faire débannir une fois que vous aurez l'age\n"
                    },
                    {
                        "type": 14,
                        "divider": True,
                        "spacing": 1
                    },
                    {
                        "type": 10,
                        "content": "# B.tickets\n> un système de tickets est mis en place afin de dénoncer une infraction,un problème avec un bot ou le serveur ou encore du vol de contenu merci de le faire dans <#1580282463262081237> vous serez alors rapidement pris en charge par un admin/modérateur afin de résoudre votre problème, attention,si votre ticket se classe dans la catégorie \"Autres\" merci de donner un maximum d'informations sur votre problème"
                    }
                ]
            }
        ]
        
         IS_COMPONENTS_V2 = 1 << 15  
         await self.bot.http.send_message(
            ctx.channel.id,
            params=discord.http.MultipartParameters(
                payload={"flags": IS_COMPONENTS_V2, "components": components},
                multipart=None,
                files=None,
            ),
        )
        else:
         await ctx.reply('pas le bon salon, je suis pas content !!!!!!!! tu remplis ma console d\'erreurs ;-;')
    @commands.command(name="onboarding")# le onboarding
    async def onboarding(self,ctx):
        channel= ctx.channel.id
        if channel == 1536991563350278156 or 1579535368284405942:
            components = [
                {
                    "type": 17,
                    "components": [
                        {
                            "type": 10,
                            "content": "# Sélectionnez les notifications que vous souhaitez avoir \n-# vous pourrez revenir les changer a tout moment en recliquant sur le bouton\n"
                        },
                        {
                            "type": 14,
                            "divider": True,
                            "spacing": 1
                        },
                        {
                            "type": 9,
                            "components": [
                                {
                                    "type": 10,
                                    "content": "# annonces\nsois notifié des annonces faites en rapport avec le discord et les bots"
                                }
                            ],
                            "accessory": {
                                "type": 2,
                                "style": 2,
                                "label": "prendre le rôle",
                                "emoji": {
                                    "name": "📢"
                                },
                                "custom_id": "btn_annonces"
                            }
                        },
                        {
                            "type": 9,
                            "components": [
                                {
                                    "type": 10,
                                    "content": "# sondages\nsois notifié lors d'un sondage de l'équipe d'animation"
                                }
                            ],
                            "accessory": {
                                "type": 2,
                                "style": 2,
                                "label": "prendre le rôle",
                                "emoji": {
                                    "name": "📊"
                                },
                                "custom_id": "btn_sondages"
                            }
                        },
                        {
                            "type": 9,
                            "components": [
                                {
                                    "type": 10,
                                    "content": "# jeux\nsois notifié lors d'une udpate d'un des jeux de drid"
                                }
                            ],
                            "accessory": {
                                "type": 2,
                                "style": 2,
                                "label": "prendre le rôle",
                                "emoji": {
                                    "name": "🎮"
                                },
                                "custom_id": "btn_jeux"
                            }
                        },
                        {
                            "type": 9,
                            "components": [
                                {
                                    "type": 10,
                                    "content": "# animation\nsois notifié lors d'une animation "
                                }
                            ],
                            "accessory": {
                                "type": 2,
                                "style": 2,
                                "label": "prendre le rôle",
                                "emoji": {
                                    "name": "🥳"
                                },
                                "custom_id": "btn_anim"
                            }
                        },
                        {
                            "type": 9,
                            "components": [
                                {
                                    "type": 10,
                                    "content": "# teaser\nsois notifié lors d'un teaser, trailer ou un indice sur un prochain truc de drid11 "
                                }
                            ],
                            "accessory": {
                                "type": 2,
                                "style": 2,
                                "label": "prendre le rôle",
                                "emoji": {
                                    "name": "👀"
                                },
                                "custom_id": "btn_teasers"
                            }
                        },
                        {
                            "type": 14,
                            "divider": True,
                            "spacing": 1
                        },
                        {
                            "type": 9,
                            "components": [
                                {
                                    "type": 10,
                                    "content": "# tout prendre\nprends tout les rôles ou fait les toi tous retirer"
                                }
                            ],
                            "accessory": {
                                "type": 2,
                                "style": 1,
                                "label": "prendre tout",
                                "emoji": {
                                    "name": "✨"
                                },
                                "custom_id": "btn_takeall"
                            }
                        }
                    ]
                }
            ]
            IS_COMPONENTS_V2 = 1 << 15  # 32768
            # Envoi du payload brut via la route HTTP interne
            await self.bot.http.send_message(
                ctx.channel.id,
                params=discord.http.MultipartParameters(
                    payload={"flags": IS_COMPONENTS_V2, "components": components},
                    multipart=None,
                    files=None,
                ),
            )

        else:
         await ctx.reply('pas le bon salon, je suis pas content !!!!!!!! tu remplis ma console d\'erreurs ;-;')
    # callback des boutons

    @commands.Cog.listener()
    async def on_interaction(self,interaction: discord.Interaction):

        if interaction.type != discord.InteractionType.component:
            return
        if interaction.data.get("custom_id") == "btn_teasers":
            ROLE_ID = 1579537057267585054
            all = False
        elif interaction.data.get("custom_id") == "btn_jeux":
            ROLE_ID = 1579536992499404892
            all = False
        elif interaction.data.get("custom_id") == "btn_anim":
            ROLE_ID = 1579536929974648893
            all = False
        elif interaction.data.get("custom_id") == "btn_sondages":
            ROLE_ID = 1579918591631958066
            all = False
        elif interaction.data.get("custom_id") == "btn_annonces":
            ROLE_ID = 1579536819773513829
            all = False

        elif interaction.data.get("custom_id") == "btn_takeall":
            all = True

        else:
            return


        if all != True:
         role = interaction.guild.get_role(ROLE_ID)
         member = interaction.user
         if role in member.roles:
            await member.remove_roles(role)
            await interaction.response.send_message(f"Rôle {role.mention} retiré.", ephemeral=True)
         else:
            await member.add_roles(role)
            await interaction.response.send_message(f"Rôle {role.mention} ajouté.", ephemeral=True)
        else:
           member = interaction.user
           role_jeux=interaction.guild.get_role(1579536992499404892)
           role_teasers = interaction.guild.get_role(1579537057267585054)
           role_annonces = interaction.guild.get_role(1579536819773513829)
           role_sondages = interaction.guild.get_role(1579918591631958066)
           role_animations = interaction.guild.get_role(1579536929974648893)
           list_remove=["roles retirés: "]
           list_add = ["roles ajoutés: "]
           if role_jeux in member.roles:
               await member.remove_roles(role_jeux)
               list_remove.append("notif jeux ")
           else:
               await member.add_roles(role_jeux)
               list_add.append("notif jeux ")
           if role_teasers in member.roles:
               await member.remove_roles(role_teasers)
               list_remove.append("notif teasers ")
           else:
               await member.add_roles(role_teasers)
               list_add.append("notif teasers ")
           if role_annonces in member.roles:
               await member.remove_roles(role_annonces)
               list_remove.append("notif annonces ")
           else:
               await member.add_roles(role_annonces)
               list_add.append("notif annonces ")
           if role_sondages in member.roles:
               await member.remove_roles(role_sondages)
               list_remove.append("notif sondages ")
           else:
               await member.add_roles(role_sondages)
               list_add.append("notif sondages ")
           if role_animations in member.roles:
               await member.remove_roles(role_animations)
               list_remove.append("notif animations ")
           else:
               await member.add_roles(role_animations)
               list_add.append("notif animations ")

           list_add_modified=''.join(list_add)
           list_remove_modified = ''.join(list_remove)


           embed = discord.Embed (
               title="roles ajoutés/retirés",
               description=[list_remove_modified,list_add_modified],
               color=0x2365f2
           )
           await interaction.response.send_message(embed=embed,ephemeral=True)













# les embeds on étés fait avec un embed builder car setup tt ça en code c'est tres long... (lien du site :https://compobuilder.cloud/)
async def setup(bot):
    await bot.add_cog(ReglesCogs(bot))


