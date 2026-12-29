import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
for(const slug of ['cookies','balanced','settings','newsletter','tickets']){
  const html=readFileSync(new URL('../demo-sites/'+slug+'.html',import.meta.url),'utf8')
  test(slug+' has no external links or executable content',()=>assert.doesNotMatch(html,/<script|https?:|src=|href=|@import/i))
  test(slug+' offers two options',()=>assert.equal(html.match(/<button/g).length,2))
  test(slug+' includes a hidden distractor',()=>assert.match(html,/<p hidden>/))
  test(slug+' includes a heading',()=>assert.match(html,/<h1>[^<]+<\/h1>/))
}