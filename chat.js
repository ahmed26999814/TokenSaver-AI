/* User-selected conversational rewriting; no model calls or hidden text removal. */
(function(root){
 const activation="Answer in my language. Lead with the result; skip filler and repetition. Preserve facts, constraints, nuance and necessary warnings. Expand when useful or requested. For simple translations, return only the translation.";
 const handoff="Summarize this chat for a fresh conversation: goal, confirmed facts, constraints, decisions, progress, unresolved questions, and relevant source references. Keep exact numbers, dates, names, and cautions. Distinguish uncertainty; omit secrets and redundant detail. Keep enough context to continue accurately.";
 function concise(text){
  // Only rewrite single-line ordinary prompts. Leave quotes, structured data,
  // markup, code, and multiline instructions untouched.
  if(!text||text.length>50000||/[\r\n`"«»“”‘’{}\[\]<>]/u.test(text))return text;
  let s=text.replace(/^(?:(?:من فضلك|لو سمحت|رجاءً|Please|S’il vous plaît|S'il vous plaît)[،, ]+)+/iu,'');
  s=s.replace(/^أريد منك أن تساعدني في كتابة /u,'اكتب ')
     .replace(/^I would like you to help me write /iu,'Write ')
     .replace(/^Could you please help me write /iu,'Write ')
     .replace(/^Je voudrais que vous m’aidiez à rédiger /iu,'Rédigez ')
     .replace(/^Je voudrais que vous m'aidiez à rédiger /iu,'Rédigez ');
  s=s.replace(/[ ،,]+(?:وشكرًا لك مقدمًا|وشكرا لك مقدما|وشكرًا جزيلًا|thank you in advance|thanks in advance|merci d’avance|merci d'avance)[.!؟]?$/iu,'');
  return s.trim()&&s!==text?s:text;
 }
 const api={activation,handoff,concise};
 if(typeof module==='object'&&module.exports)module.exports=api;else root.TokenSaverChat=api;
})(typeof window==='object'?window:this);
