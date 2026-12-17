import os
import random
import threading
from flask import Flask
import discord
from discord.ext import commands

# 24시간 서버 유지를 위한 미니 웹서버
app = Flask(__name__)

@app.route('/')
def home():
    return "Rem Bot is Online 24/7!"

def run_web():
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)

# 디스코드 봇 기본 설정
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

def rem_embed(title, desc, footer_text=None, user_name=""):
    embed = discord.Embed(title=title, description=desc, color=0x89CFF0)
    footer = footer_text if footer_text else f"언제나 {user_name}님 곁에 있는 렘 올림 💙"
    embed.set_footer(text=footer)
    return embed

# GTA 5 / 6 선택용 버튼 클래스
class GtaView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="GTA 5 정보", style=discord.ButtonStyle.primary, emoji="🏙️", custom_id="gta5_btn")
    async def gta5_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        desc = (
            f"**{interaction.user.display_name}**님, 로스 산토스에서 큰돈을 버실 수 있도록 렘이 핵심 루트를 정리했습니다!\n\n"
            "━━━━━━━━━━━━━━━━━━\n"
            "💰 **1. 초반 ~ 종결 돈벌기 루트**\n"
            "• **초반 무자본:** '클러킹 벨 농장 기습'으로 초기 자금 50만 달러를 빠르게 모으세요.\n"
            "• **최고 효율(1인 습격):** **코사트카(잠수함)**를 구매한 뒤 **카요 페리코 습격**을 반복하는 것이 가장 확실한 돈벌이입니다.\n"
            "• **패시브 수익:** 나이트클럽, 벙커, 산 안드레아스 용병 사업장을 업그레이드해 두면 자동으로 돈이 쌓입니다.\n\n"
            "━━━━━━━━━━━━━━━━━━\n"
            "🚘 **2. 필수 구매 이동수단**\n"
            "• **방탄 구루마:** 총알이 거의 뚫리지 않아 초반 모든 습격과 임무에서 렘처럼 든든하게 지켜줍니다.\n"
            "• **오프레서 Mk2 / 스패로우:** 하늘을 날아 이동 시간을 절반 이하로 줄여주는 필수 작업용 기체입니다."
        )
        await interaction.response.send_message(embed=rem_embed("🏙️ 렘의 GTA 5 (온라인) 종합 가이드", desc, f"언제나 안전 운전하세요, {interaction.user.display_name}님! 💙"))

    @discord.ui.button(label="GTA 6 정보", style=discord.ButtonStyle.success, emoji="🌴", custom_id="gta6_btn")
    async def gta6_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        desc = (
            f"**{interaction.user.display_name}**님, 차기작 GTA 6에 대해 렘이 조사해 온 핵심 정보입니다!\n\n"
            "━━━━━━━━━━━━━━━━━━\n"
            "🗺️ **1. 배경 무대 (레오니다 주)**\n"
            "• 시리즈의 전설적인 도시 **바이스 시티(Vice City)**를 포함한 광활한 레오니다(Leonida) 주가 무대입니다.\n"
            "• 화려한 해변과 도심은 물론, 악어가 출몰하는 늪지대와 외곽 고속도로까지 엄청난 규모와 디테일을 자랑합니다.\n\n"
            "━━━━━━━━━━━━━━━━━━\n"
            "👥 **2. 주인공 및 게임 특징**\n"
            "• 시리즈 최초로 여성 주인공 **루시아(Lucia)**와 파트너 **제이슨(Jason)**의 듀오 스토리로 진행됩니다.\n"
            "• 훨씬 정교해진 경찰 AI 추격전, SNS와 연동되는 오픈월드 이벤트, 차세대 물리 엔진이 적용되어 압도적인 몰입감을 선사합니다."
        )
        await interaction.response.send_message(embed=rem_embed("🌴 렘의 GTA 6 핵심 정보 가이드", desc, f"바이스 시티에서의 모험도 렘이 함께할게요! 💙"))

@bot.event
async def on_ready():
    bot.add_view(GtaView())
    print(f"로그인 성공: {bot.user}")

# 1. 기본 명령어 (도움말, 인사, 운세, 주사위)
@bot.command(name="도움말")
async def help_cmd(ctx):
    desc = (
        f"**{ctx.author.display_name}**님, 렘이 도와드릴 수 있는 모든 명령어 목록입니다!\n\n"
        "💙 **기본 & 미니게임**\n"
        "`!안녕` · `!운세` · `!주사위`\n\n"
        "🎮 **PC · 모바일 · 스팀 인기 게임**\n"
        "`!브롤` · `!브롤가이드` · `!발로` · `!롤` · `!배그` · `!피파` · `!gta` · `!퓨키가디스`\n\n"
        "🧱 **로블록스 인기 게임별 공략**\n"
        "`!계란훔치기` · `!파운드유` · `!라이벌` · `!더미믹` · `!모노크롬` · `!임계값` · `!메뚜기집`"
    )
    await ctx.send(embed=rem_embed("📘 렘의 명령어 메뉴판", desc, user_name=ctx.author.display_name))

@bot.command(name="안녕")
async def hello_cmd(ctx):
    u = ctx.author.display_name
    msgs = [
        f"어서 오세요, {u}님! 오늘도 렘이 곁에서 성심성의껏 보필하겠습니다.",
        f"기다리고 있었습니다, {u}님. 혹시 피곤하신 곳은 없으신가요? 차라도 한 잔 준비해 드릴까요?",
        f"안녕하세요, {u}님! 오늘 하루도 {u}님께 기분 좋은 일만 가득하길 렘이 기도할게요.",
        f"부르셨나요, {u}님? 언제든 말씀만 해주세요. 렘은 항상 {u}님 편이니까요!",
        f"오늘도 무사히 와주셔서 감사합니다, {u}님. 렘이 최선을 다해 도와드리겠습니다!"
    ]
    await ctx.send(embed=rem_embed("💙 렘의 인사", random.choice(msgs), user_name=u))

@bot.command(name="운세")
async def fortune_cmd(ctx):
    u = ctx.author.display_name
    fortunes = [
        f"**(대길)** 구름 한 점 없이 맑은 하늘처럼 모든 일이 술술 풀릴 거예요! {u}님이 웃으시면 렘도 정말 행복합니다.",
        "**(길)** 기분 좋은 소식이나 작은 행운이 찾아올 징조예요. 렘이 옆에서 행운이 닿도록 응원하고 있을게요!",
        "**(소길)** 크게 튀는 일은 없지만, 평온하고 따뜻한 하루가 될 거예요. 무리하지 마시고 렘이 내어드리는 차처럼 여유를 가져보세요.",
        "**(평범)** 잔잔한 호수 같은 하루입니다. 조금 심심하시다면 언제든 렘을 불러주세요. 즐겁게 해드릴게요!",
        "**(주의)** 오늘은 돌다리도 두드려 보고 건너는 게 좋겠어요. 혹시 힘든 일이 생기더라도 걱정 마세요, 렘이 반드시 지켜드릴 테니까요!"
    ]
    desc = f"**{u}**님의 오늘 운세를 렘이 정성껏 보았습니다!\n\n✨ **오늘의 결과:**\n👉 {random.choice(fortunes)}"
    await ctx.send(embed=rem_embed("🔮 렘이 점쳐드리는 오늘의 운세", desc, user_name=u))

@bot.command(name="주사위")
async def dice_cmd(ctx):
    await ctx.send(f"🎲 **{ctx.author.display_name}** 님이 주사위를 굴려 **{random.randint(1, 6)}** 이(가) 나왔습니다!")

# 2. GTA 버튼 명령어
@bot.command(name="gta")
async def gta_cmd(ctx):
    desc = f"**{ctx.author.display_name}**님, 어느 시리즈의 정보가 궁금하신가요?\n아래 버튼을 눌러주시면 렘이 바로 안내해 드릴게요!"
    await ctx.send(embed=rem_embed("🚗 렘의 GTA 시리즈 안내", desc, user_name=ctx.author.display_name), view=GtaView())

# 3. 브롤스타즈 명령어
@bot.command(name="브롤")
async def brawl_tip_cmd(ctx):
    u = ctx.author.display_name
    tips = [
        f"체력이 깎였을 때는 무리해서 공격하지 마세요! 3초 동안 공격과 피격을 멈추면 자동 회복이 시작된답니다. {u}님이 다치시면 렘이 슬퍼요.",
        "오토 에임(빠른 발사)은 아주 가까운 거리에서만 쓰시고, 중·장거리에서는 상대가 움직이는 방향을 예측해서 직접 조준해 보세요!",
        "부쉬(덤불)에 들어가기 전에는 반드시 기본 공격을 한두 발 쏴서 적이 숨어있는지 먼저 확인하는 습관을 들이세요!",
        "궁극기 게이지를 꽉 채웠다고 바로 쓰지 마시고, 상대의 회피기나 가젯이 빠졌을 때 결정타로 쓰시면 훨씬 유리합니다!",
        "하이퍼차지는 게이지가 찼을 때 아끼지 말고 한타(교전) 시작 직전에 켜서 폭발적인 화력으로 상대를 압도해 보세요!"
    ]
    desc = f"**{u}**님의 연승을 위해 렘이 열심히 조사해 온 비법입니다!\n\n💡 **오늘의 브롤 팁:**\n👉 {random.choice(tips)}"
    await ctx.send(embed=rem_embed("🎮 렘이 준비한 브롤스타즈 실전 팁!", desc, f"{u}님의 트로피 상승을 렘이 응원합니다! 💙"))

@bot.command(name="브롤가이드")
async def brawl_guide_cmd(ctx):
    u = ctx.author.display_name
    desc = (
        f"**{u}**님이 전장에서 승리하실 수 있도록 렘이 최신 정보들로 정리했습니다!\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "⚔️ **1. 전투 기초 시스템**\n"
        "• **자동 체력 회복:** 공격하거나 맞지 않은 상태로 **3초**가 지나면 체력이 자동으로 회복됩니다.\n"
        "• **탄창 관리:** 최대 3발인 탄창을 한 번에 다 쓰지 말고 1발씩 아껴두어야 근접전에서 유리합니다.\n"
        "• **궁극기 & 하이퍼차지:** 적에게 피해를 주어 게이지를 채우고, 한타 타이밍에 하이퍼차지를 켜서 압도해 보세요.\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "💰 **2. 주요 재화 및 사용처**\n"
        "• **🟡 코인:** 레벨 업, 가젯, 기어, 스타 파워, 하이퍼차지 구매용 핵심 재화\n"
        "• **🟣 파워 포인트(PP):** 코인과 함께 브롤러 파워 레벨을 올릴 때 필요\n"
        "• **🟢 보석:** 하이퍼차지 특가 상품이나 시즌 특별 스킨 구매에 추천\n"
        "• **🔵 크레딧:** 스타 로드에서 새로운 브롤러 해금용 / **✨ 블링:** 스킨·꾸미기 전용\n\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "🏆 **3. 경쟁전(랭크전) 가이드**\n"
        "• **티어 순서:** 브론즈 ➔ 실버 ➔ 골드 ➔ 다이아몬드 ➔ 신화 ➔ 전설 ➔ 마스터 ➔ **프로(Pro)**\n"
        "• **브론즈 ~ 골드:** 밴 없이 단판 승부 / **다이아몬드:** 밴·픽 적용 단판 승부\n"
        "• **신화 이상:** 밴·픽 + **3판 2선승제**로 진행되므로 9레벨 이상 브롤러를 다수 준비하세요!"
    )
    await ctx.send(embed=rem_embed("📘 렘의 브롤스타즈 종합 가이드", desc, f"언제나 {u}님의 프로 티어 달성을 렘이 응원합니다! 💙"))

# 4. 기타 게임 가이드 명령어 사전
GUIDES = {
    "발로": ("🔫 렘의 발로란트 실전 가이드", "아이언 ➔ 브론즈 ➔ 실버 ➔ 골드 ➔ 플래티넘 ➔ 다이아몬드 ➔ 초월자 ➔ 불멸 ➔ **레디언트**\n\n• **브레이킹:** 멈추는 순간 반동을 잡고 헤드라인 높이에 조준점을 두세요.\n• **스파이크 운영:** 설치 후 무리하게 나가기보다 해체 소리를 들으며 시간을 끄세요.\n• **경제 관리:** 팀원들과 돈을 맞춰 바이 라운드와 이코 라운드 호흡을 맞추세요."),
    "롤": ("⚔️ 렘의 리그 오브 레전드(LoL) 가이드", "아이언 ➔ 브론즈 ➔ 실버 ➔ 골드 ➔ 플래티넘 ➔ 에메랄드 ➔ 다이아몬드 ➔ 마스터 ➔ 그랜드마스터 ➔ **챌린저**\n\n• **CS 수급:** 킬 욕심보다 미니언 막타를 놓치지 않는 것이 성장의 기본입니다.\n• **시야 & 오브젝트:** 유충, 드래곤, 바론 생성 1분 전에는 미리 라인을 밀고 시야를 장악하세요."),
    "배그": ("🍳 렘의 배틀그라운드 생존 가이드", "브론즈 ➔ 실버 ➔ 골드 ➔ 플래티넘 ➔ **크리스탈** ➔ 다이아몬드 ➔ 마스터 ➔ **서바이버**\n\n• **파밍 & 투척무기:** AR/DMR 조합과 연막탄·수류탄을 넉넉히 챙기세요.\n• **자기장 & 사플:** 후반 자기장 안쪽 능선을 선점하고 발소리와 총성 방향을 집중해서 들으세요."),
    "피파": ("⚽ 렘의 FC 온라인 핵심 가이드", "유망주 ➔ 세미프로 ➔ 프로 ➔ 월드클래스 ➔ 챌린저스 ➔ **슈퍼 챔피언스**\n\n• **급여 관리:** 공격수·미드필더에 높은 급여를 투자하고 풀백·골키퍼에서 급여를 아끼세요.\n• **팀 컬러 & 수비:** 클럽/국가 팀 컬러 보너스를 맞추고 수비수는 패스 길목부터 차단하세요."),
    "퓨키가디스": ("🍷 렘의 퓨키 가디스 샷 트릭 공략", "• **기본 규칙:** 술의 악마 팜 수르와 술잔을 번갈아 마시며 상대 취기 게이지를 먼저 가득 채우면 승리합니다.\n• **생존 팁:** 체크 트릭으로 도수를 먼저 확인하고, 독한 술이 남았을 땐 트릭 카드로 상대 턴에 떠넘기세요. 코인으로 영혼 강화(최대 취기 증가)를 해두는 것이 유리합니다!"),
    "계란훔치기": ("🥚 렘의 계란을 훔치다(Steal an Egg) 공략", "• **알 구별:** 알은 크기와 모양으로 등급이 나뉩니다. 클수록 수익이 높지만 무겁고 부화 시간이 깁니다.\n• **성장 순서:** 도감을 채운 뒤 **트레일(속도 배수) ➔ 러닝머신(이동 속도)** 순서로 업그레이드하세요. 매주 일요일 새벽 1시에 주간 업데이트가 열립니다!"),
    "파운드유": ("👁️ 렘의 He Found You 생존 가이드", "• **은신 기초:** 카운트다운 종료 전 시야가 가려지는 오브젝트 내부나 사각지대에 숨으세요.\n• **수색 대처:** 술래가 근처에 있을 땐 움직이지 말고, 추격전 대비를 위해 문과 통로 위치를 미리 외워두세요."),
    "라이벌": ("🔫 렘의 라이벌(RIVALS) 필승 가이드", "• **무빙 핵심:** 슬라이딩과 점프를 섞어 상대의 에임을 흔드세요.\n• **추천 세팅:** 중거리용 돌격소총(AR), 근접 폭딜용 리볼버/샷건, 기동성용 낫(Scythe) 조합으로 고지대를 선점하세요."),
    "더미믹": ("🏮 렘의 더 미믹(The Mimic) 공략", "• **미로 탐색:** 벽 한쪽을 기준으로 삼아 열쇠와 퍼즐 단서를 모으세요.\n• **추격 대처:** 추격음이 들리면 즉시 전력 질주로 코너를 돌아 시야에서 벗어나고, 파티원과 열쇠 위치를 공유하세요."),
    "모노크롬": ("黑白 렘의 모노크롬(MONOCHROME) 공략", "• **파트 1:** 미로 구역에서 열쇠 4개와 4자리 비밀번호를 찾아 엘리베이터를 가동하세요.\n• **파트 2:** 쇠지렛대와 전기실 열쇠로 분전함을 수리하세요. 막힐 땐 **H키(힌트)**를 적극 활용해 보세요!"),
    "임계값": ("🎙️ 렘의 임계값(Threshold) 생존 가이드", "• **소음 주의:** 괴물들이 소리에 민감하게 반응합니다! 마이크 소음과 발소리를 최소화하며 이동하세요.\n• **탈출 핵심:** 어두운 방을 수색해 열쇠를 찾고, 괴물의 기척이 느껴지면 불을 끄고 구석에 숨으세요."),
    "메뚜기집": ("🦗 렘의 메뚜기집(House of The Locust) 공략", "• **필수 아이템 5종:** 키카드, 와이어 커터, 빨강·파랑·노랑 블록을 모두 찾아 제자리에 배치해야 탈출합니다.\n• **괴물 회피:** 복도에서 괴물을 마주치면 즉시 방 안으로 들어가 문을 닫고 시야를 차단하세요.")
}

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    content = message.content.strip()
    if content.startswith("!"):
        cmd_name = content[1:].split()[0]
        if cmd_name in GUIDES:
            title, body = GUIDES[cmd_name]
            u = message.author.display_name
            desc = f"**{u}**님을 위해 렘이 정리한 핵심 가이드입니다!\n\n━━━━━━━━━━━━━━━━━━\n{body}"
            await message.channel.send(embed=rem_embed(title, desc, user_name=u))
            return
    await bot.process_commands(message)

if __name__ == "__main__":
    threading.Thread(target=run_web, daemon=True).start()
    token = os.environ.get("DISCORD_TOKEN")
    bot.run(token)
