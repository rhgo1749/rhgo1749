"""Render the English, Korean, Chinese, and Japanese profile READMEs.

The visual structure lives here so the four language files cannot drift apart.
Run this after editing the content dictionaries, then inspect the generated HTML.
"""

from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
BASE = "https://github.com/rhgo1749/rhgo1749"
EMAIL = "rhtlemfwkd@gmail.com"
COFFEE = "https://buymeacoffee.com/h4v3fun"
CTRLHANGUL = "https://rhgo1749.github.io/ctrlhangul/"

LANGUAGES = [
    ("en", "English", "README.md"),
    ("ko", "한국어", "README.ko.md"),
    ("zh", "中文", "README.zh.md"),
    ("ja", "日本語", "README.ja.md"),
]


def link(label, url):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def meta(items):
    rendered = []
    for label, url in items:
        rendered.append(link(label, url) if url else escape(label))
    return " · ".join(rendered)


PAGES = {
    "en": {
        "role": "Independent AI Systems Developer",
        "intro": [
            "I build and evaluate AI infrastructure, from multi-GPU LLM inference to reliable agent integrations.",
            "Five years of public-sector IT operations in air-gapped environments shaped my focus on reliability, reproducibility, and practical engineering.",
        ],
        "location": "Seoul, Korea",
        "selected": [
            {
                "slug": "hermes-antigravity-acp",
                "title": "Hermes Antigravity ACP",
                "url": "https://github.com/rhgo1749/hermes-antigravity-acp",
                "lines": [
                    "Integrating Antigravity with Hermes Agent.",
                    "Session reliability, safe tool boundaries, and reproducible cross-platform installations.",
                ],
                "meta": [("Python", None), ("Repository", "https://github.com/rhgo1749/hermes-antigravity-acp")],
            },
            {
                "slug": "hermes-kanban-capacity",
                "title": "Hermes Kanban Capacity",
                "url": "https://github.com/rhgo1749/hermes-kanban-capacity",
                "lines": [
                    "A local dashboard tab, CLI command, and tool for Hermes Kanban.",
                    "Read-only SQLite reporting for concurrency and local/cloud model-pool usage, with no core overrides.",
                ],
                "meta": [
                    ("Python", None),
                    ("JavaScript", None),
                    ("Repository", "https://github.com/rhgo1749/hermes-kanban-capacity"),
                ],
            },
            {
                "slug": "multi-gpu-inference",
                "title": "Multi-GPU Inference Research",
                "url": "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe",
                "lines": [
                    "Memory sharing and workload-dependent trade-offs between independent GPU lanes and pipelined inference.",
                    "Raw measurements, benchmark harnesses, and reproducible experiments on 3× RTX 5070 Ti.",
                ],
                "meta": [
                    ("Python", None),
                    ("Shell", None),
                    ("Repository", "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe"),
                ],
            },
            {
                "slug": "ctrlhangul",
                "title": "CtrlHangul",
                "url": CTRLHANGUL,
                "lines": [
                    "An Android keyboard designed to reduce friction between Korean/English input.",
                    "And AI-assisted development. Public guide and project page.",
                ],
                "meta": [
                    ("HTML", None),
                    ("CSS", None),
                    ("Website", CTRLHANGUL),
                    ("Repository", "https://github.com/rhgo1749/ctrlhangul"),
                ],
            },
        ],
        "contributions": [
            {
                "slug": "hermes-agent",
                "title": "Hermes Agent",
                "url": "https://github.com/NousResearch/hermes-agent",
                "lines": [
                    "Two plugins accepted into the community plugin catalog.",
                    "Hermes Antigravity ACP and Hermes Kanban Capacity.",
                ],
                "meta": [
                    ("Python", None),
                    ("PR #153182", "https://github.com/NousResearch/hermes-agent/pull/153182"),
                    ("PR #162480", "https://github.com/NousResearch/hermes-agent/pull/162480"),
                ],
            },
            {
                "slug": "strata",
                "title": "Strata",
                "url": "https://github.com/Niko1221/Strata",
                "lines": [
                    "Shared expert-arena research adopted upstream.",
                    "Released as --shared-expert-arena in v0.1.30.",
                ],
                "meta": [
                    ("Upstream", "https://github.com/Niko1221/Strata"),
                    ("v0.1.30", "https://github.com/Niko1221/Strata/releases/tag/v0.1.30"),
                    ("PR #129", "https://github.com/Niko1221/Strata/pull/129"),
                ],
            },
        ],
        "activity_note": "Commit dial uses KST. Commit history is sampled from public repositories, up to 100 commits per repository; languages are measured by code size.",
        "open_to": "Open to AI systems and LLM infrastructure roles.",
        "support": "Optional support for independent development. Support is voluntary and does not unlock features or benefits.",
    },
    "ko": {
        "role": "독립 AI 시스템 개발자",
        "intro": [
            "멀티 GPU LLM 추론부터 안정적인 에이전트 통합까지, AI 인프라를 구축하고 검증합니다.",
            "5년간 공공기관 폐쇄망 전산 환경에서 시스템을 운영한 경험이 신뢰성, 재현성, 실용적인 엔지니어링을 중시하게 만들었습니다.",
        ],
        "location": "서울, 대한민국",
        "selected": [
            {
                "slug": "hermes-antigravity-acp",
                "title": "Hermes Antigravity ACP",
                "url": "https://github.com/rhgo1749/hermes-antigravity-acp",
                "lines": [
                    "Antigravity와 Hermes Agent를 통합합니다.",
                    "세션 신뢰성, 안전한 도구 사용 경계, 재현 가능한 크로스플랫폼 설치에 중점을 둡니다.",
                ],
                "meta": [("Python", None), ("저장소", "https://github.com/rhgo1749/hermes-antigravity-acp")],
            },
            {
                "slug": "hermes-kanban-capacity",
                "title": "Hermes Kanban Capacity",
                "url": "https://github.com/rhgo1749/hermes-kanban-capacity",
                "lines": [
                    "Hermes Kanban 동시성 설정과 모델 풀 사용량을 확인하는 대시보드 탭, CLI 명령 및 도구.",
                    "읽기 전용 SQLite 집계를 사용하며 코어를 오버라이드하지 않습니다.",
                ],
                "meta": [
                    ("Python", None),
                    ("JavaScript", None),
                    ("저장소", "https://github.com/rhgo1749/hermes-kanban-capacity"),
                ],
            },
            {
                "slug": "multi-gpu-inference",
                "title": "멀티 GPU 추론 연구",
                "url": "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe",
                "lines": [
                    "메모리 공유와 독립 GPU 레인, 파이프라인 추론 사이의 워크로드별 절충점을 연구합니다.",
                    "RTX 5070 Ti 3장을 활용한 원시 측정 데이터와 재현 가능한 실험을 제공합니다.",
                ],
                "meta": [
                    ("Python", None),
                    ("Shell", None),
                    ("저장소", "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe"),
                ],
            },
            {
                "slug": "ctrlhangul",
                "title": "CtrlHangul",
                "url": CTRLHANGUL,
                "lines": [
                    "한영 입력과 AI 지원 개발 과정의 불편을 줄이기 위한 Android 키보드.",
                    "공개 안내 페이지와 프로젝트 링크를 제공합니다.",
                ],
                "meta": [
                    ("HTML", None),
                    ("CSS", None),
                    ("웹사이트", CTRLHANGUL),
                    ("저장소", "https://github.com/rhgo1749/ctrlhangul"),
                ],
            },
        ],
        "contributions": [
            {
                "slug": "hermes-agent",
                "title": "Hermes Agent",
                "url": "https://github.com/NousResearch/hermes-agent",
                "lines": [
                    "커뮤니티 플러그인 카탈로그에 두 플러그인이 채택되었습니다.",
                    "Hermes Antigravity ACP와 Hermes Kanban Capacity.",
                ],
                "meta": [
                    ("Python", None),
                    ("PR #153182", "https://github.com/NousResearch/hermes-agent/pull/153182"),
                    ("PR #162480", "https://github.com/NousResearch/hermes-agent/pull/162480"),
                ],
            },
            {
                "slug": "strata",
                "title": "Strata",
                "url": "https://github.com/Niko1221/Strata",
                "lines": [
                    "공유 전문가 메모리 아레나 연구가 업스트림에 채택되었습니다.",
                    "v0.1.30에서 --shared-expert-arena 기능으로 출시되었습니다.",
                ],
                "meta": [
                    ("업스트림", "https://github.com/Niko1221/Strata"),
                    ("v0.1.30", "https://github.com/Niko1221/Strata/releases/tag/v0.1.30"),
                    ("PR #129", "https://github.com/Niko1221/Strata/pull/129"),
                ],
            },
        ],
        "activity_note": "커밋 다이얼은 KST 기준입니다. 커밋 기록은 공개 저장소에서 저장소당 최대 100건을 샘플링하며, 언어 분포는 코드 크기를 기준으로 합니다.",
        "open_to": "AI 시스템 및 LLM 인프라 관련 직무에 열려 있습니다.",
        "support": "독립 개발을 위한 선택적 후원입니다. 후원은 자발적이며 기능을 잠금 해제하지 않습니다.",
    },
    "zh": {
        "role": "独立 AI 系统开发者",
        "intro": [
            "我致力于构建和评估 AI 基础设施，涵盖多 GPU LLM 推理与可靠的智能体集成。",
            "五年公共部门隔离网络 IT 运维经验，使我注重系统可靠性、可复现性与务实的工程实践。",
        ],
        "location": "首尔，韩国",
        "selected": [
            {
                "slug": "hermes-antigravity-acp",
                "title": "Hermes Antigravity ACP",
                "url": "https://github.com/rhgo1749/hermes-antigravity-acp",
                "lines": [
                    "将 Antigravity 与 Hermes Agent 集成。",
                    "重点关注会话可靠性、安全的工具调用边界及可复现的跨平台安装。",
                ],
                "meta": [("Python", None), ("仓库", "https://github.com/rhgo1749/hermes-antigravity-acp")],
            },
            {
                "slug": "hermes-kanban-capacity",
                "title": "Hermes Kanban Capacity",
                "url": "https://github.com/rhgo1749/hermes-kanban-capacity",
                "lines": [
                    "用于查看和管理 Hermes Kanban 并发配置及模型池用量的桌面标签页、CLI 命令与工具。",
                    "基于只读 SQLite 统计且无核心覆写。",
                ],
                "meta": [
                    ("Python", None),
                    ("JavaScript", None),
                    ("仓库", "https://github.com/rhgo1749/hermes-kanban-capacity"),
                ],
            },
            {
                "slug": "multi-gpu-inference",
                "title": "多 GPU 推理研究",
                "url": "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe",
                "lines": [
                    "研究内存共享以及独立 GPU 通道与流水线推理在不同工作负载下的权衡。",
                    "提供基于三张 RTX 5070 Ti 的原始测量数据和可复现实验。",
                ],
                "meta": [
                    ("Python", None),
                    ("Shell", None),
                    ("仓库", "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe"),
                ],
            },
            {
                "slug": "ctrlhangul",
                "title": "CtrlHangul",
                "url": CTRLHANGUL,
                "lines": [
                    "旨在降低韩英输入及 AI 辅助开发过程中操作负担的 Android 键盘。",
                    "提供公开指南与项目页面。",
                ],
                "meta": [
                    ("HTML", None),
                    ("CSS", None),
                    ("网站", CTRLHANGUL),
                    ("仓库", "https://github.com/rhgo1749/ctrlhangul"),
                ],
            },
        ],
        "contributions": [
            {
                "slug": "hermes-agent",
                "title": "Hermes Agent",
                "url": "https://github.com/NousResearch/hermes-agent",
                "lines": [
                    "两款插件已被社区插件目录收录。",
                    "Hermes Antigravity ACP 与 Hermes Kanban Capacity。",
                ],
                "meta": [
                    ("Python", None),
                    ("PR #153182", "https://github.com/NousResearch/hermes-agent/pull/153182"),
                    ("PR #162480", "https://github.com/NousResearch/hermes-agent/pull/162480"),
                ],
            },
            {
                "slug": "strata",
                "title": "Strata",
                "url": "https://github.com/Niko1221/Strata",
                "lines": [
                    "共享专家内存区研究被上游采纳。",
                    "并以 --shared-expert-arena 功能随 v0.1.30 发布。",
                ],
                "meta": [
                    ("上游", "https://github.com/Niko1221/Strata"),
                    ("v0.1.30", "https://github.com/Niko1221/Strata/releases/tag/v0.1.30"),
                    ("PR #129", "https://github.com/Niko1221/Strata/pull/129"),
                ],
            },
        ],
        "activity_note": "提交时间拨盘采用 KST。提交记录从公开仓库抽样，每个仓库最多 100 条；语言分布按代码大小统计。",
        "open_to": "欢迎 AI 系统及 LLM 基础设施相关的工作机会。",
        "support": "独立开发的可选支持。支持完全自愿，不会解锁任何功能或权益。",
    },
    "ja": {
        "role": "独立系 AI 시스템 개발자",
        "intro": [
            "マルチ GPU による LLM 推論から信頼性の高いエージェント連携まで、AI インフラを構築と評価に取り組んでいます。",
            "公共機関の閉域網における5年間の IT 運用経験をもとに、信頼性、再現性、実用的なエンジニアリングを重視しています。",
        ],
        "location": "서울, 한국",
        "selected": [
            {
                "slug": "hermes-antigravity-acp",
                "title": "Hermes Antigravity ACP",
                "url": "https://github.com/rhgo1749/hermes-antigravity-acp",
                "lines": [
                    "Antigravity と Hermes Agent を統合します。",
                    "セッション信頼性、安全なツール利用の境界、再現可能なクロスプラットフォーム環境に焦点を当てています。",
                ],
                "meta": [("Python", None), ("リポジトリ", "https://github.com/rhgo1749/hermes-antigravity-acp")],
            },
            {
                "slug": "hermes-kanban-capacity",
                "title": "Hermes Kanban Capacity",
                "url": "https://github.com/rhgo1749/hermes-kanban-capacity",
                "lines": [
                    "Hermes Kanban の並列実行設定とモデルプール利用状況を確認するダッシュボードタブ、CLI コマンドとツール。",
                    "読み取り専用 SQLite 集計を使用し、コアをオーバーライドしません。",
                ],
                "meta": [
                    ("Python", None),
                    ("JavaScript", None),
                    ("リポジトリ", "https://github.com/rhgo1749/hermes-kanban-capacity"),
                ],
            },
            {
                "slug": "multi-gpu-inference",
                "title": "マルチ GPU 推論研究",
                "url": "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe",
                "lines": [
                    "メモリ共有と独立 GPU レーンおよびパイプライン推論のワークロード別のトレードオフを研究しています。",
                    "RTX 5070 Ti 3枚による生の測定データと再現可能な実験を提供しています。",
                ],
                "meta": [
                    ("Python", None),
                    ("Shell", None),
                    ("リポジトリ", "https://github.com/rhgo1749/qwen3.8-flash-next-strata-gpu-per-lane-recipe"),
                ],
            },
            {
                "slug": "ctrlhangul",
                "title": "CtrlHangul",
                "url": CTRLHANGUL,
                "lines": [
                    "韓国語・英語の入力と AI 支援開発における操作の負担を軽減する Android キーボード。",
                    "公開ガイドとプロジェクトページを提供しています。",
                ],
                "meta": [
                    ("HTML", None),
                    ("CSS", None),
                    ("ウェブサイト", CTRLHANGUL),
                    ("リポジトリ", "https://github.com/rhgo1749/ctrlhangul"),
                ],
            },
        ],
        "contributions": [
            {
                "slug": "hermes-agent",
                "title": "Hermes Agent",
                "url": "https://github.com/NousResearch/hermes-agent",
                "lines": [
                    "2つのプラグインがコミュニティプラグインカタログに採用されました。",
                    "Hermes Antigravity ACPとHermes Kanban Capacity。",
                ],
                "meta": [
                    ("Python", None),
                    ("PR #153182", "https://github.com/NousResearch/hermes-agent/pull/153182"),
                    ("PR #162480", "https://github.com/NousResearch/hermes-agent/pull/162480"),
                ],
            },
            {
                "slug": "strata",
                "title": "Strata",
                "url": "https://github.com/Niko1221/Strata",
                "lines": [
                    "共有エキスパートメモリアリーナの研究成果がアップストリームに採用されました。",
                    "v0.1.30の--shared-expert-arena機能として公開されています。",
                ],
                "meta": [
                    ("アップストリーム", "https://github.com/Niko1221/Strata"),
                    ("v0.1.30", "https://github.com/Niko1221/Strata/releases/tag/v0.1.30"),
                    ("PR #129", "https://github.com/Niko1221/Strata/pull/129"),
                ],
            },
        ],
        "activity_note": "コミットダイアルは KST 基準です。コミット履歴は公開リポジトリからリポジトリあたり最大100件を抽出し、言語分布はコードサイズで計測しています。",
        "open_to": "AI システムおよび LLM インフラ関連の仕事の機会を歓迎しています。",
        "support": "独立した開発への任意のサポートです。サポートは自発的なものであり、機能のロック解除などはありません。",
    },
}


def picture(kind, slug, alt, width):
    if kind == "hero":
        dark, light = "assets/hero-dark.svg", "assets/hero-light.svg"
    elif kind == "habits":
        dark, light = "assets/habits-dark.svg", "assets/habits-light.svg"
    elif kind == "icon":
        dark, light = f"assets/icons/{slug}-dark.svg", f"assets/icons/{slug}-light.svg"
    else:
        dark, light = f"assets/type/{slug}-dark.svg", f"assets/type/{slug}-light.svg"
    return (
        f'<picture><source media="(prefers-color-scheme: dark)" srcset="{dark}">'
        f'<img src="{light}" width="{width}" alt="{escape(alt, quote=True)}"></picture>'
    )


def section(slug, title):
    return picture("type", slug, title, "100%")


def entry(item, prefix):
    lines = "<br>".join(escape(line) for line in item["lines"])
    return (
        f'<p><a href="{escape(item["url"], quote=True)}">'
        f'{picture("type", f"{prefix}-{item['slug']}", item["title"], "1000")}</a><br>'
        f'{lines}<br><sub>{meta(item["meta"])}</sub></p>'
    )


def navigation(current):
    parts = []
    for code, label, filename in LANGUAGES:
        if code == current:
            parts.append(f"<strong>{escape(label)}</strong>")
        else:
            parts.append(link(label, f"{BASE}/blob/main/{filename}"))
    return " · ".join(parts)


def render_page(code):
    data = PAGES[code]
    selected = "\n".join(entry(item, "work") for item in data["selected"])
    contributions = "\n".join(entry(item, "contrib") for item in data["contributions"])
    icons = "\n".join(picture("icon", name, name.upper(), "132") for name in ("python", "javascript", "cpp", "shell"))
    find_links = " · ".join(
        [
            link("GitHub", "https://github.com/rhgo1749"),
            link("Email", f"mailto:{EMAIL}"),
            link("CtrlHangul", CTRLHANGUL),
        ]
    )
    return f'''<!-- Generated by tools/build_readmes.py. Edit that file, then regenerate all four READMEs. -->
<div align="center">
<p>{navigation(code)}</p>
{picture("hero", "", "GONUS — Independent AI Systems Developer", "100%")}
<p><strong>{escape(data["role"])}</strong></p>
<p>{'<br>'.join(escape(line) for line in data["intro"])}</p>
<p><code>@rhgo1749</code> · {escape(data["location"])}</p>
<br>
{section("selected-work", "Selected Work")}
{selected}
<br>
{section("open-source", "Open Source")}
{contributions}
<br>
{section("stack", "Stack")}
<p>{icons}</p>
<br>
{section("activity", "Activity")}
{picture("habits", "", "Commit times by hour in KST and languages by code size", "100%")}
<p><sub>{escape(data["activity_note"])}</sub></p>
<br>
{section("find-me", "Find Me")}
<p>{find_links}</p>
<p><sub>{escape(data["open_to"])}</sub></p>
<hr>
<p>{link("Email", f"mailto:{EMAIL}")} · {link("Buy Me a Coffee", COFFEE)}</p>
<p><sub>{escape(data["support"])}</sub></p>
</div>
'''


def main():
    for code, _, filename in LANGUAGES:
        (ROOT / filename).write_text(render_page(code), encoding="utf-8")
        print(f"Rendered {filename}")


if __name__ == "__main__":
    main()
