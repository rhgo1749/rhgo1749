"""Render the English, Korean, Chinese, and Japanese Hardware Datasheet READMEs.

All four language files are rendered from this single source so structure,
assets, and links stay synchronized.
"""

from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
BASE = "https://github.com/rhgo1749/rhgo1749"
EMAIL = "rhtlemfwkd@gmail.com"
COFFEE = "https://buymeacoffee.com/h4v3fun"
CTRLHANGUL = "https://rhgo1749.github.io/ctrlhangul/"
CTRLHANGUL_PLAY = "https://play.google.com/store/apps/details?id=com.h4v3fun.ctrlhangul"

LANGUAGES = [
    ("en", "EN", "README.md"),
    ("ko", "KO", "README.ko.md"),
    ("zh", "ZH", "README.zh.md"),
    ("ja", "JA", "README.ja.md"),
]


def link(label, url):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def link_row(items):
    return " &nbsp;·&nbsp; ".join(link(label, url) for label, url in items)


PAGES = {
    "en": {
        "selected": [
            {
                "slug": "work-hermes-antigravity-acp",
                "title": "Hermes Antigravity ACP",
                "url": "https://github.com/rhgo1749/hermes-antigravity-acp",
                "desc": "Integrating Antigravity with Hermes Agent, focused on session reliability, safe tool boundaries, and reproducible cross-platform installations.",
                "links": [("Repository →", "https://github.com/rhgo1749/hermes-antigravity-acp")],
            },
            {
                "slug": "work-hermes-kanban-capacity",
                "title": "Hermes Kanban Capacity",
                "url": "https://github.com/rhgo1749/hermes-kanban-capacity",
                "desc": "Local dashboard tab, CLI command, and tool for inspecting and managing Hermes Kanban concurrency and local/cloud model-pool usage via read-only SQLite reporting, with no core overrides.",
                "links": [("Repository →", "https://github.com/rhgo1749/hermes-kanban-capacity")],
            },
            {
                "slug": "work-multi-gpu-inference",
                "title": "Multi-GPU Inference Research",
                "url": "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe",
                "desc": "Investigating memory sharing and workload-dependent trade-offs between independent GPU lanes and pipelined inference, with raw measurements, benchmark harnesses, and reproducible experiments on 3× RTX 5070 Ti.",
                "links": [("Repository →", "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe")],
            },
            {
                "slug": "work-ctrlhangul",
                "title": "CtrlHangul",
                "url": CTRLHANGUL,
                "desc": "An Android keyboard designed to reduce friction between Korean/English input and AI-assisted development.",
                "links": [
                    ("Website →", CTRLHANGUL),
                    ("Google Play →", CTRLHANGUL_PLAY),
                ],
            },
        ],
        "contributions": [
            {
                "slug": "contrib-hermes-agent",
                "title": "Hermes Agent",
                "url": "https://github.com/NousResearch/hermes-agent",
                "desc": "Two plugins accepted into the community plugin catalog: Hermes Antigravity ACP and Hermes Kanban Capacity.",
                "links": [
                    ("NousResearch/hermes-agent →", "https://github.com/NousResearch/hermes-agent"),
                    ("PR #153182", "https://github.com/NousResearch/hermes-agent/pull/153182"),
                    ("PR #162480", "https://github.com/NousResearch/hermes-agent/pull/162480"),
                ],
            },
            {
                "slug": "contrib-strata",
                "title": "Strata",
                "url": "https://github.com/Niko1221/Strata",
                "desc": "Shared expert-arena research adopted upstream and released as --shared-expert-arena in v0.1.30.",
                "links": [
                    ("Niko1221/Strata →", "https://github.com/Niko1221/Strata"),
                    ("v0.1.30", "https://github.com/Niko1221/Strata/releases/tag/v0.1.30"),
                    ("PR #129", "https://github.com/Niko1221/Strata/pull/129"),
                ],
            },
        ],
        "activity_note": "Commit spectrum uses KST (UTC+9). History is sampled from public repositories (up to 100 commits per repository); language shares are measured by code size.",
        "open_to": "Open to AI systems and LLM infrastructure roles.",
        "support": "Optional support for independent development. Support is voluntary and does not unlock features or benefits.",
    },
    "ko": {
        "selected": [
            {
                "slug": "work-hermes-antigravity-acp",
                "title": "Hermes Antigravity ACP",
                "url": "https://github.com/rhgo1749/hermes-antigravity-acp",
                "desc": "세션 신뢰성, 안전한 도구 사용 경계, 재현 가능한 크로스플랫폼 설치에 초점을 맞춘 Antigravity와 Hermes Agent 통합 플러그인.",
                "links": [("저장소 →", "https://github.com/rhgo1749/hermes-antigravity-acp")],
            },
            {
                "slug": "work-hermes-kanban-capacity",
                "title": "Hermes Kanban Capacity",
                "url": "https://github.com/rhgo1749/hermes-kanban-capacity",
                "desc": "코어 변경 없이 읽기 전용 SQLite 집계를 바탕으로 Hermes Kanban 동시성과 로컬·클라우드 모델 풀 사용량을 조회·관리하는 데스크톱 대시보드 탭, CLI 명령, 도구.",
                "links": [("저장소 →", "https://github.com/rhgo1749/hermes-kanban-capacity")],
            },
            {
                "slug": "work-multi-gpu-inference",
                "title": "멀티 GPU 추론 연구",
                "url": "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe",
                "desc": "메모리 공유와 독립 GPU 레인, 파이프라인 추론 간의 워크로드별 절충점을 분석합니다. RTX 5070 Ti 3장 기반 원시 측정치, 벤치마크 도구, 재현 가능한 실험을 제공합니다.",
                "links": [("저장소 →", "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe")],
            },
            {
                "slug": "work-ctrlhangul",
                "title": "CtrlHangul",
                "url": CTRLHANGUL,
                "desc": "한영 입력과 AI 기반 개발 과정의 마찰을 줄이기 위해 설계한 Android 개발자 키보드.",
                "links": [
                    ("웹사이트 →", CTRLHANGUL),
                    ("Google Play →", CTRLHANGUL_PLAY),
                ],
            },
        ],
        "contributions": [
            {
                "slug": "contrib-hermes-agent",
                "title": "Hermes Agent",
                "url": "https://github.com/NousResearch/hermes-agent",
                "desc": "Hermes Antigravity ACP와 Hermes Kanban Capacity 두 플러그인이 커뮤니티 플러그인 카탈로그에 채택되었습니다.",
                "links": [
                    ("NousResearch/hermes-agent →", "https://github.com/NousResearch/hermes-agent"),
                    ("PR #153182", "https://github.com/NousResearch/hermes-agent/pull/153182"),
                    ("PR #162480", "https://github.com/NousResearch/hermes-agent/pull/162480"),
                ],
            },
            {
                "slug": "contrib-strata",
                "title": "Strata",
                "url": "https://github.com/Niko1221/Strata",
                "desc": "공유 전문가 메모리 아레나 연구가 업스트림에 채택되어 v0.1.30의 --shared-expert-arena 기능으로 출시되었습니다.",
                "links": [
                    ("Niko1221/Strata →", "https://github.com/Niko1221/Strata"),
                    ("v0.1.30", "https://github.com/Niko1221/Strata/releases/tag/v0.1.30"),
                    ("PR #129", "https://github.com/Niko1221/Strata/pull/129"),
                ],
            },
        ],
        "activity_note": "커밋 스펙트럼은 KST(UTC+9) 기준입니다. 공개 저장소에서 저장소당 최대 100건의 커밋을 샘플링하며, 언어 분포는 코드 크기 기준입니다.",
        "open_to": "AI 시스템 및 LLM 인프라 관련 직무에 열려 있습니다.",
        "support": "독립 개발을 위한 선택적 후원입니다. 후원은 자발적이며 기능을 잠금 해제하지 않습니다.",
    },
    "zh": {
        "selected": [
            {
                "slug": "work-hermes-antigravity-acp",
                "title": "Hermes Antigravity ACP",
                "url": "https://github.com/rhgo1749/hermes-antigravity-acp",
                "desc": "将 Antigravity 与 Hermes Agent 集成，重点关注会话可靠性、安全的工具调用边界及可复现的跨平台安装。",
                "links": [("仓库 →", "https://github.com/rhgo1749/hermes-antigravity-acp")],
            },
            {
                "slug": "work-hermes-kanban-capacity",
                "title": "Hermes Kanban Capacity",
                "url": "https://github.com/rhgo1749/hermes-kanban-capacity",
                "desc": "基于只读 SQLite 统计且无核心覆写的桌面仪表板标签页、CLI 命令与工具，用于查看和管理 Hermes Kanban 并发配置及本地/云端模型池用量。",
                "links": [("仓库 →", "https://github.com/rhgo1749/hermes-kanban-capacity")],
            },
            {
                "slug": "work-multi-gpu-inference",
                "title": "多 GPU 推理研究",
                "url": "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe",
                "desc": "研究内存共享以及独立 GPU 通道与流水线推理在不同工作负载下的权衡，提供基于三张 RTX 5070 Ti 的原始测量数据、基准工具和可复现实验。",
                "links": [("仓库 →", "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe")],
            },
            {
                "slug": "work-ctrlhangul",
                "title": "CtrlHangul",
                "url": CTRLHANGUL,
                "desc": "旨在降低韩英输入及 AI 辅助开发过程中操作摩擦的 Android 开发者键盘。",
                "links": [
                    ("网站 →", CTRLHANGUL),
                    ("Google Play →", CTRLHANGUL_PLAY),
                ],
            },
        ],
        "contributions": [
            {
                "slug": "contrib-hermes-agent",
                "title": "Hermes Agent",
                "url": "https://github.com/NousResearch/hermes-agent",
                "desc": "Hermes Antigravity ACP 与 Hermes Kanban Capacity 两款插件已被社区插件目录收录。",
                "links": [
                    ("NousResearch/hermes-agent →", "https://github.com/NousResearch/hermes-agent"),
                    ("PR #153182", "https://github.com/NousResearch/hermes-agent/pull/153182"),
                    ("PR #162480", "https://github.com/NousResearch/hermes-agent/pull/162480"),
                ],
            },
            {
                "slug": "contrib-strata",
                "title": "Strata",
                "url": "https://github.com/Niko1221/Strata",
                "desc": "共享专家内存区研究被上游采纳，并以 --shared-expert-arena 功能随 v0.1.30 发布。",
                "links": [
                    ("Niko1221/Strata →", "https://github.com/Niko1221/Strata"),
                    ("v0.1.30", "https://github.com/Niko1221/Strata/releases/tag/v0.1.30"),
                    ("PR #129", "https://github.com/Niko1221/Strata/pull/129"),
                ],
            },
        ],
        "activity_note": "提交活跃频谱采用 KST (UTC+9)。提交记录从公开仓库抽样（每个仓库最多 100 条），语言占比按代码大小统计。",
        "open_to": "欢迎 AI 系统及 LLM 基础设施相关的工作机会。",
        "support": "独立开发的可选支持。支持完全自愿，不会解锁任何功能或权益。",
    },
    "ja": {
        "selected": [
            {
                "slug": "work-hermes-antigravity-acp",
                "title": "Hermes Antigravity ACP",
                "url": "https://github.com/rhgo1749/hermes-antigravity-acp",
                "desc": "セッション信頼性、安全なツール利用境界、再現可能なクロスプラットフォーム導入に焦点を当てた Antigravity と Hermes Agent の統合プラグイン。",
                "links": [("リポジトリ →", "https://github.com/rhgo1749/hermes-antigravity-acp")],
            },
            {
                "slug": "work-hermes-kanban-capacity",
                "title": "Hermes Kanban Capacity",
                "url": "https://github.com/rhgo1749/hermes-kanban-capacity",
                "desc": "コアを改変せず読み取り専用 SQLite 集計に基づいて Hermes Kanban の並列度とローカル・クラウドモデルプールの使用量を確認・管理するダッシュボードタブ、CLI コマンド、ツール。",
                "links": [("リポジトリ →", "https://github.com/rhgo1749/hermes-kanban-capacity")],
            },
            {
                "slug": "work-multi-gpu-inference",
                "title": "マルチ GPU 推論研究",
                "url": "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe",
                "desc": "メモリ共有と独立 GPU レーンおよびパイプライン推論のワークロード別トレードオフを検証。RTX 5070 Ti 3枚による生の計測データ、ベンチマーク、再現可能な実験を提供しています。",
                "links": [("リポジトリ →", "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe")],
            },
            {
                "slug": "work-ctrlhangul",
                "title": "CtrlHangul",
                "url": CTRLHANGUL,
                "desc": "韓国語・英語の入力と AI 支援開発における操作負荷を軽減するために設計した Android 開発者向けキーボード。",
                "links": [
                    ("ウェブサイト →", CTRLHANGUL),
                    ("Google Play →", CTRLHANGUL_PLAY),
                ],
            },
        ],
        "contributions": [
            {
                "slug": "contrib-hermes-agent",
                "title": "Hermes Agent",
                "url": "https://github.com/NousResearch/hermes-agent",
                "desc": "Hermes Antigravity ACP と Hermes Kanban Capacity の2つのプラグインがコミュニティプラグインカタログに採用されました。",
                "links": [
                    ("NousResearch/hermes-agent →", "https://github.com/NousResearch/hermes-agent"),
                    ("PR #153182", "https://github.com/NousResearch/hermes-agent/pull/153182"),
                    ("PR #162480", "https://github.com/NousResearch/hermes-agent/pull/162480"),
                ],
            },
            {
                "slug": "contrib-strata",
                "title": "Strata",
                "url": "https://github.com/Niko1221/Strata",
                "desc": "共有エキスパートメモリアリーナの研究成果がアップストリームに採用され、v0.1.30 の --shared-expert-arena 機能として公開されました。",
                "links": [
                    ("Niko1221/Strata →", "https://github.com/Niko1221/Strata"),
                    ("v0.1.30", "https://github.com/Niko1221/Strata/releases/tag/v0.1.30"),
                    ("PR #129", "https://github.com/Niko1221/Strata/pull/129"),
                ],
            },
        ],
        "activity_note": "コミットスペクトラムは KST (UTC+9) 基準です。公開リポジトリからリポジトリあたり最大100件のコミットを抽出し、言語比率はコードサイズで計測しています。",
        "open_to": "AI システムおよび LLM インフラ関連の仕事の機会を歓迎しています。",
        "support": "独立した開発への任意のサポートです。サポートは自発的なものであり、機能のロック解除などはありません。",
    },
}


def picture(path_prefix, alt):
    return (
        f'<picture><source media="(prefers-color-scheme: dark)" srcset="{path_prefix}-dark.svg">'
        f'<img src="{path_prefix}-light.svg" width="100%" alt="{escape(alt, quote=True)}"></picture>'
    )


def navigation(current):
    parts = []
    for code, label, filename in LANGUAGES:
        if code == current:
            parts.append(f"<code><strong>[{label}]</strong></code>")
        else:
            url = "https://github.com/rhgo1749" if code == "en" else f"{BASE}/blob/main/{filename}"
            parts.append(f'<a href="{url}"><code>{label}</code></a>')
    return " / ".join(parts)


def render_entry(item):
    return (
        f'<p><a href="{escape(item["url"], quote=True)}">'
        f'{picture(f"assets/entries/{item['slug']}", item["title"])}</a><br>\n'
        f'{escape(item["desc"])}<br>\n'
        f'<sub>{link_row(item["links"])}</sub></p>'
    )


def render_page(code):
    data = PAGES[code]
    selected = "\n".join(render_entry(item) for item in data["selected"])
    contributions = "\n".join(render_entry(item) for item in data["contributions"])
    contact_links = link_row(
        [
            ("GitHub", "https://github.com/rhgo1749"),
            ("Email", f"mailto:{EMAIL}"),
            ("CtrlHangul", CTRLHANGUL),
            ("Buy Me a Coffee", COFFEE),
        ]
    )
    return f"""<!-- Generated by tools/build_readmes.py. Edit that file, then regenerate all four READMEs. -->
<p>{navigation(code)}</p>

{picture("assets/hero", "GONUS — Independent AI Systems Developer")}

<br>

{picture("assets/sections/selected-work", "01 Selected Work")}
{selected}

<br>

{picture("assets/sections/open-source", "02 Open Source")}
{contributions}

<br>

{picture("assets/sections/telemetry", "03 Telemetry & Stack")}
<p>{picture("assets/habits", "24-hour KST commit spectrum and public repository language distribution")}</p>
<p>{picture("assets/stack", "Core stack: Python, C++, JavaScript, Shell/Linux")}</p>
<p><sub>{escape(data["activity_note"])}</sub></p>

<hr>

<p><strong>{escape(data["open_to"])}</strong><br>
{contact_links}</p>
<p><sub>{escape(data["support"])}</sub></p>
"""


def main():
    for code, _, filename in LANGUAGES:
        (ROOT / filename).write_text(render_page(code), encoding="utf-8")
        print(f"Rendered {filename}")


if __name__ == "__main__":
    main()
