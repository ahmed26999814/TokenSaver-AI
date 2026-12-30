import unittest
from chat_compact import concise
class ChatCompact(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(concise('من فضلك، أريد منك أن تساعدني في كتابة رسالة من 3 أسطر دون ذكر الاسم، وشكرًا لك مقدمًا.'),'اكتب رسالة من 3 أسطر دون ذكر الاسم')
        self.assertEqual(concise('Please, I would like you to help me write an email, thank you in advance.'),'Write an email')
        self.assertEqual(concise("S'il vous plaît, Je voudrais que vous m'aidiez à rédiger un texte, merci d'avance."),'Rédigez un texte')
    def test_protected(self):
        for text in ['Please, translate "no"','Please, \nleave as is','Please, {x:1}','Please, `npm test`','لا تحذف 123','Please,']:
            self.assertEqual(concise(text),text)
    def test_negation(self):
        self.assertEqual(concise('Please, do not remove 123'),'do not remove 123')
