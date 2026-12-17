/** 课程指定的三位待调研学者：既能课堂快速定位，也保留任意学者手动输入入口。 */
export interface PresetScholar {
  name: string;
  english_name: string;
  institution: string;
  lab: string;
  aliases: string[];
  interests: string[];
}

export const PRESET_SCHOLARS: PresetScholar[] = [
  {
    name: '俞凯',
    english_name: 'Kai Yu',
    institution: 'Shanghai Jiao Tong University',
    lab: 'X-LANCE',
    aliases: ['Kai Yu'],
    interests: ['语音识别', '语音合成', '人机交互', 'Speech Recognition'],
  },
  {
    name: '陈露',
    english_name: 'Lu Chen',
    institution: 'Shanghai Jiao Tong University',
    lab: 'X-LANCE',
    aliases: ['Lu Chen'],
    interests: ['对话系统', '自然语言处理', '口语理解', 'Dialogue System'],
  },
  {
    name: '王瑞',
    english_name: 'Rui Wang',
    institution: 'Shanghai Jiao Tong University',
    lab: 'Language Intelligence Lab',
    aliases: ['Rui Wang'],
    interests: ['语言建模', '计算语言学', '机器翻译', 'Machine Translation'],
  },
];

/** 按姓名、英文名、别名、机构、研究方向过滤预设学者 */
export function filterScholars(keyword: string): PresetScholar[] {
  const q = keyword.trim().toLowerCase();
  if (!q) return PRESET_SCHOLARS;
  return PRESET_SCHOLARS.filter((s) =>
    [s.name, s.english_name, s.institution, s.lab, ...s.aliases, ...s.interests]
      .join(' ')
      .toLowerCase()
      .includes(q),
  );
}
