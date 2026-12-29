const assert=require('node:assert/strict');
const c=require('./chat.js');
let cases=0;
for(const [prefix,body,suffix,expected] of [
 ['من فضلك، أريد منك أن تساعدني في كتابة ','رسالة من 3 أسطر دون ذكر الاسم','، وشكرًا لك مقدمًا.','اكتب '],
 ['Please, I would like you to help me write ','an email under 100 words without dates',', thank you in advance.','Write '],
 ["S'il vous plaît, Je voudrais que vous m'aidiez à rédiger ",'un texte de 5 lignes sans prénom',", merci d'avance.","Rédigez "]
]){
 for(let i=1;i<=30;i++){
  const input=prefix+body+' '+i+suffix;
  assert.equal(c.concise(input),expected+body+' '+i);cases++;
 }
}
for(const s of ['ما معنى كلمة اقتصاد؟','ترجم إلى الفرنسية','لا تحذف الرقم 123','Please, do not remove 123','Please, "thank you in advance"','من فضلك، "لا أريد ذلك"','Please, \nkeep this line','Please, <code>foo</code>','Please, {x: 42}','Please, `npm test`','Please,','Please, [1, 2]']){
 const got=c.concise(s);
 if(s==='Please, do not remove 123')assert.equal(got,'do not remove 123');
 else assert.equal(got,s);
 cases++;
}
console.log('PASS',cases,'chat cases');
