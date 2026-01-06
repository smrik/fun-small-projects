import re
import csv
from datetime import datetime

# Paste your export text here
export_text = """The Autobiography of John Stuart Mill by John Stuart Mill

Book last read: 2025-12-07 17:11:36
Percentage read: 58%


Chapter 2: I
Highlight
Chapter progress: 2.94%
Highlight:  seems proper that I should prefix to the following biographical sketch some mention of the reasons which have made me think it desirable that I should leave behind me such a memorial of so uneventful a life as mine.


Chapter 6: V
Highlight
Chapter progress: 4.0%
Highlight: I had what might truly be called an object in life; to be a reformer of the world. My conception of my own happiness was entirely identified with this object


Chapter 6: V
Highlight
Chapter progress: 4.0%
Highlight:  was in a dull state of nerves, such as everybody is occasionally liable to; unsusceptible to enjoyment or pleasurable excitement; one of those moods when what is pleasure at other times, becomes insipid or indifferent


Chapter 6: V
Highlight
Chapter progress: 6.0%
Highlight: Hardly anything had power to cause me even a few minutes’ oblivion of it. For some months the cloud seemed to grow thicker and thicker


Chapter 6: V
Highlight
Chapter progress: 6.0%
Highlight: ? I seemed to have nothing left to live for


Chapter 6: V
Highlight
Chapter progress: 6.0%
Highlight: your objects in life were realized; that all the changes in institutions and opinions which you are looking forward to, could be completely effected at this very instant: would this be a great joy and happiness to you?” And an irrepressible self-consciousness distinctly answered, “No!” At this my heart sank within me: the whole foundation on which my life was constructed fell down.


Chapter 6: V
Highlight
Chapter progress: 8.0%
Highlight: I sought no comfort by speaking to others of what I felt


Chapter 6: V
Highlight
Chapter progress: 8.0%
Highlight:  I felt, too, that mine was not an interesting, or in any way respectable distress. There was nothing in it to attract sympathy


Chapter 6: V
Highlight
Chapter progress: 8.0%
Highlight: My father, to whom it would have been natural to me to have recourse in any practical difficulties, was the last person to whom, in such a case as this, I looked for help.


Chapter 6: V
Highlight
Chapter progress: 8.0%
Highlight: and I saw no use in giving him the pain of thinking that his plans had failed,


Chapter 6: V
Highlight
Chapter progress: 16.0%
Highlight: I had had (as I reflected) some gratification of vanity at too early an age: I had obtained some distinction and felt myself of some importance, before the desire of distinction and of importance had grown into a passion: and little as it was which I had attained, yet having been attained too early, like all pleasures enjoyed too soon, it had made me blasé and indifferent to the pursuit


Chapter 6: V
Highlight
Chapter progress: 16.0%
Highlight: During this time I was not incapable of my usual occupations. I went on with them mechanically, by the mere force of habit.


Chapter 6: V
Highlight
Chapter progress: 18.0%
Highlight:  I frequently asked myself, if I could, or if I was bound to go on living, when life must be passed in this manner. I generally answered to myself that I did not think I could possibly bear it beyond a year. When


Chapter 6: V
Highlight
Chapter progress: 20.0%
Highlight: Relieved from my ever-present sense of irremediable wretchedness, I gradually found that the ordinary incidents of life could again give me some pleasure; that I could again find enjoyment, not intense, but sufficient for cheerfulness, in sunshine and sky, in books, in conversation, in public affairs; and that there was, once more, excitement, though of a moderate, kind, in exerting myself for my opinions, and for the public good. Thus the cloud gradually drew off, and I again enjoyed life; and though I had several relapses, some of which lasted many months, I never again was as miserable as I had been


Chapter 6: V
Highlight
Chapter progress: 22.0%
Highlight: But I now thought that this end was only to be attained by not making it the direct end. Those only are happy (I thought) who have their minds fixed on some object other than their own happiness; on the happiness of others, on the improvement of mankind, even on some art or pursuit, followed not as a means, but as itself an ideal end. Aiming thus at something else, they find happiness by the way


Chapter 6: V
Highlight
Chapter progress: 22.0%
Highlight: Ask yourself whether you are happy, and you cease to be so. The only chance is to treat, not happiness, but some end external to it, as the purpose of life.


Chapter 6: V
Highlight
Chapter progress: 22.0%
Highlight: Let your self-consciousness, your scrutiny, your self-interrogation, exhaust themselves on that; and if otherwise fortunately circumstanced you will inhale happiness with the air you breathe, without dwelling on it or thinking about it, without either forestalling it in imagination, or putting it to flight by fatal questioning. This theory now became the basis of my philosophy of life.


Chapter 6: V
Highlight
Chapter progress: 24.0%
Highlight: that I, for the first time, gave its proper place, among the prime necessities of human well-being, to the internal culture of the individual. I ceased to attach almost exclusive importance to the ordering of outward circumstances, and the training of the human being for speculation and for action.


Chapter 6: V
Highlight
Chapter progress: 26.0%
Highlight: The good, however, was much impaired by the thought that the pleasure of music (as is quite true of such pleasure as this was, that of mere tune) fades with familiarity, and requires either to be revived by intermittence, or fed by continual novelty


Chapter 6: V
Highlight
Chapter progress: 26.0%
Highlight: And it is very characteristic both of my then state, and of the general tone of my mind at this period of my life, that I was seriously tormented by the thought of the exhaustibility of musical combinations.


Chapter 6: V
Highlight
Chapter progress: 26.0%
Highlight: The only one of the imaginative arts in which I had from childhood taken great pleasure, was music; the best effect of which (and in this it surpasses perhaps every other art) consists in exciting enthusiasm;


Chapter 6: V
Highlight
Chapter progress: 28.0%
Highlight: consists only of five tones and two semitones, which can be put together in only a limited number of ways, of which but a small proportion are beautiful: most of these, it seemed to me, must have been already discovered, and there could not be room for a long succession of Mozarts and Webers, to strike out, as these had done, entirely new and surpassingly rich veins of musical beauty. This source of anxiety may, perhaps, be thought to resemble that of the philosophers of Laputa, who feared lest the sun should be burnt out


Chapter 6: V
Highlight
Chapter progress: 28.0%
Highlight: . I felt that the flaw in my life, must be a flaw in life itself; that the question was, whether, if the reformers of society and government could succeed in their objects, and every person in the community were free and in a state of physical comfort, the pleasures of life, being no longer kept up by struggle and privation, would cease to be pleasures


Chapter 6: V
Highlight
Chapter progress: 34.62%
Highlight: I found that he too had had similar experience to mine; that he also had felt that the first freshness of youthful enjoyment of life was not lasting


Chapter 6: V
Highlight
Chapter progress: 69.23%
Highlight: The scheme gradually unfolded by the St. Simonians, under which the labour and capital of society would be managed for the general account of the community, every individual being required to take a share of labour, either as thinker, teacher, artist, or producer, all being classed according to their capacity, and remunerated according to their work, appeared to me a far superior description of Socialism to Owen’s


Chapter 6: V
Highlight
Chapter progress: 69.23%
Highlight: Their aim seemed to me desirable and rational, however their means might be inefficacious; and though I neither believed in the practicability, nor in


Chapter 6: V
Highlight
Chapter progress: 71.15%
Highlight: the beneficial operation of their social machinery, I felt that the proclamation of such an ideal of human society could not but tend to give a beneficial direction to the efforts of others to bring society, as at present constituted, nearer to some ideal standard


Chapter 6: V
Highlight
Chapter progress: 78.85%
Highlight: riches, and the signs of riches, were almost the only things really respected, and the life of the people was mainly devoted to the pursuit of them. I thought, that while the higher and richer classes held the power of government, the instruction and improvement of the mass of the people were contrary to the self-interest of those classes, because tending to render the people more powerful for throwing off the yoke


Chapter 6: V
Highlight
Chapter progress: 78.85%
Highlight: but if the democracy obtained a large, and perhaps the principal share, in the governing power, it would become the interest of the opulent classes to promote their education, in order to ward off really mischievous errors, and especially those which would lead to unjust violations of property. On these grounds I was not only as ardent as ever for democratic institutions, but earnestly hoped that Owenite, St. Simonian, and all other anti-property doctrines might spread widely among the poorer classes; not that I thought those doctrines true, or desired that they should be acted on, but in order that the higher classes might be made


Chapter 6: V
Highlight
Chapter progress: 80.77%
Highlight: to see that they had more to fear from the poor when uneducated than when educated


Chapter 6: V
Highlight
Chapter progress: 92.31%
Highlight: My father’s tone of thought and feeling, I now felt myself at a great distance from: greater, indeed, than a full and calm explanation and reconsideration on both sides, might have shown to exist in reality. But my father was not one with whom calm and


Chapter 6: V
Highlight
Chapter progress: 94.23%
Highlight: full explanations on fundamental points of doctrine could be expected, at least with one whom he might consider as, in some sort, a deserter from his 


Chapter 7: VI
Highlight
Chapter progress: 5.41%
Highlight: Least of all could this be true of her, with whom self-improvement, progress in the highest and in all senses, was a law of her nature;


Chapter 7: VI
Highlight
Chapter progress: 10.81%
Highlight: Her intellectual gifts did but minister to a moral character at once the noblest and the best balanced which I have ever met with in life. Her unselfishness was not that of a taught system of duties, but of a heart which thoroughly identified itself with the feelings of others, and often went to excess in consideration for them by imaginatively investing their feelings with the intensity of its own


Chapter 7: VI
Highlight
Chapter progress: 10.81%
Highlight: The passion of justice might have been thought to be her strongest feeling, but for her boundless generosity, and a lovingness ever ready to


Chapter 7: VI
Highlight
Chapter progress: 13.51%
Highlight: pour itself forth upon any or all human beings who were capable of giving the smallest feeling in return. The rest of her moral characteristics were such as naturally accompany these qualities of mind and heart: the most genuine modesty combined with the loftiest pride; a simplicity and sincerity which were absolute, towards all who were fit to receive them; the utmost scorn of whatever was mean and cowardly, and a burning indignation at everything brutal or tyrannical, faithless or dishonourable in conduct and character, while making the broadest distinction between mala in se and mere mala prohibita﻿—between acts giving evidence of intrinsic badness in feeling and character, and those which are only violations of conventions either good or bad, violations which, whether in themselves right or wrong, are capable of being committed by persons in every other respect lovable or admirable

"""

# Parse entries
entries = []
current_book = "The Autobiography of John Stuart Mill"
lines = export_text.split('\n')
i = 0
while i < len(lines):
    line = lines[i].strip()
    if 'Chapter ' in line and ':' in line:
        chapter_match = re.search(r'Chapter \d+:\s*(\w+)', line)
        chapter = chapter_match.group(1) if chapter_match else ''
        i += 1
        # Next line should be "Highlight"
        if i < len(lines) and lines[i].strip() == 'Highlight':
            i += 1
            # Next line should be "Chapter progress: X%"
            if i < len(lines):
                progress_line = lines[i].strip()
                progress_match = re.search(r'Chapter progress: ([\d.]+%)', progress_line)
                progress = progress_match.group(1) if progress_match else ''
                i += 1
                # Next line should be "Highlight: <text>"
                if i < len(lines) and lines[i].strip().startswith('Highlight:'):
                    highlight = lines[i].strip()[10:].strip()  # Remove "Highlight: "
                    entries.append({
                        'url': "https://api.raindrop.io/v2/raindrop/1478020597/file?type=application/epub+zip",
                        'folder': f"{current_book}",
                        'title': f"Chapter {chapter} ({progress})",
                        'note': highlight,
                        'tags': '',
                        'created': ''
                    })
                    i += 1
                else:
                    i += 1
            else:
                i += 1
        else:
            i += 1
    else:
        i += 1

# Write CSV for Raindrop import
with open('kobo_raindrop.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['url', 'folder', 'title', 'note', 'tags', 'created'])
    writer.writeheader()
    writer.writerows(entries)

print(f"Exported {len(entries)} highlights to kobo_raindrop.csv")
