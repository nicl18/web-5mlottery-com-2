from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

# 示例关联URL和关键词（仅作为普通配置数据）
SAMPLE_URL = "https://web-5mlottery.com"
SAMPLE_KEYWORD = "500万网彩票"

@dataclass
class KeywordNote:
    """使用 dataclass 组织单条关键词笔记"""
    keyword: str
    url: str
    tags: List[str] = field(default_factory=list)
    comment: str = ""
    created_at: Optional[str] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def short_summary(self, max_keyword_len: int = 20) -> str:
        kw = self.keyword[:max_keyword_len] + "..." if len(self.keyword) > max_keyword_len else self.keyword
        return f"[{self.created_at}] {kw} -> {self.url}"

@dataclass
class KeywordNoteCollection:
    """一组关键词笔记的集合"""
    notes: List[KeywordNote] = field(default_factory=list)
    source: str = "manual"

    def add(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def filter_by_tag(self, tag: str) -> "KeywordNoteCollection":
        filtered = [n for n in self.notes if tag in n.tags]
        return KeywordNoteCollection(notes=filtered, source=self.source)

    def sort_by_date(self, reverse: bool = True) -> None:
        self.notes.sort(key=lambda n: n.created_at or "", reverse=reverse)

def format_notes_as_text(collection: KeywordNoteCollection, include_comment: bool = False) -> str:
    """将笔记集合格式化为可读文本"""
    lines = []
    lines.append(f"关键词笔记集合 (来源: {collection.source})")
    lines.append("=" * 40)
    for i, note in enumerate(collection.notes, 1):
        lines.append(f"{i}. 关键词: {note.keyword}")
        lines.append(f"   URL: {note.url}")
        if note.tags:
            lines.append(f"   标签: {', '.join(note.tags)}")
        if include_comment and note.comment:
            lines.append(f"   备注: {note.comment}")
        lines.append(f"   创建时间: {note.created_at}")
        lines.append("")
    return "\n".join(lines)

def format_notes_as_markdown(collection: KeywordNoteCollection) -> str:
    """将笔记集合格式化为 Markdown 表格"""
    header = "| 序号 | 关键词 | URL | 标签 | 创建时间 |"
    separator = "|------|--------|-----|------|----------|"
    rows = []
    for i, note in enumerate(collection.notes, 1):
        tags_str = ", ".join(note.tags) if note.tags else "-"
        row = f"| {i} | {note.keyword} | {note.url} | {tags_str} | {note.created_at} |"
        rows.append(row)
    return "\n".join([header, separator] + rows)

def build_sample_collection() -> KeywordNoteCollection:
    """构建一个示例笔记集合（含关联数据）"""
    col = KeywordNoteCollection(source="sample_data")
    col.add(KeywordNote(
        keyword=SAMPLE_KEYWORD,
        url=SAMPLE_URL,
        tags=["彩票", "示例"],
        comment="这是一个示例关键词笔记，用于演示 dataclass 组织方式"
    ))
    col.add(KeywordNote(
        keyword="Python 学习笔记",
        url="https://example.com/python-notes",
        tags=["编程", "学习"],
        comment="日常学习记录"
    ))
    col.add(KeywordNote(
        keyword="数据分析",
        url="https://example.com/data-analysis",
        tags=["数据", "工具"],
    ))
    return col

def main():
    # 创建示例集合
    collection = build_sample_collection()

    # 按日期排序（最新在前）
    collection.sort_by_date()

    # 输出纯文本格式
    print("=== 纯文本格式 ===")
    print(format_notes_as_text(collection, include_comment=True))

    # 输出 Markdown 格式
    print("\n=== Markdown 表格格式 ===")
    print(format_notes_as_markdown(collection))

    # 按标签过滤示例
    print("\n=== 过滤出标签为'示例'的笔记 ===")
    filtered = collection.filter_by_tag("示例")
    for note in filtered.notes:
        print(note.short_summary())

if __name__ == "__main__":
    main()