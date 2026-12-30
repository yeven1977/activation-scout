'use strict';
const fs=require('fs'),vm=require('vm'),assert=require('assert');
class E {constructor(tag){this.tagName=tag;this.children=[];this.value='';this.checked=false;this.textContent='';this.listeners={}}append(...els){this.children.push(...els)}replaceChildren(){this.children=[]}addEventListener(k,f){this.listeners[k]=f}}
const ids=['use','country','party','payment','research','provider','native','smart','preference','consent','limits','decision','results','resultsCount'];
const els=Object.fromEntries(ids.map(i=>[i,new E('div')]));
Object.assign(els.use,{value:'all'});els.country.value='FR';els.party.value='customer';els.payment.value='all';els.provider.value='unknown';els.native.value='yes';els.smart.value='no';els.preference.value='neutral';els.consent.value='no';els.limits.value='no';
const env={document:{getElementById:i=>els[i],createElement:t=>new E(t)},window:{}};vm.createContext(env);
vm.runInContext(fs.readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0],env);
assert.equal(els.resultsCount.textContent,'1 résultat');assert.equal(els.results.children.length,1);assert(els.decision.textContent.includes('Aucune nouvelle intégration'));
els.payment.value='fiat';els.payment.listeners.change();assert.equal(els.resultsCount.textContent,'0 résultats');
els.party.value='partner';els.party.listeners.change();assert.equal(els.resultsCount.textContent,'1 résultat');
els.party.value='customer';els.payment.value='all';els.research.checked=true;els.research.listeners.change();assert.equal(els.resultsCount.textContent,'5 résultats');
els.use.value='domains';els.payment.value='credits';els.use.listeners.change();assert.equal(els.resultsCount.textContent,'1 résultat');assert(els.results.children[0].className.includes('hold'));
els.native.value='no';els.smart.value='yes';els.provider.value='google';els.native.listeners.change();assert(els.decision.textContent.includes('demander l’accord'));
els.consent.value='yes';els.consent.listeners.change();assert(els.decision.textContent.includes('Vérifier que Lite'));
els.limits.value='yes';els.limits.listeners.change();assert(els.decision.textContent.includes('Reclaim Lite peut être examiné'));assert(els.decision.textContent.includes('autorisation explicite'));
els.preference.value='native_only';els.preference.listeners.change();assert(els.decision.textContent.includes('aucune inscription'));
console.log('PASS 8 DOM scenarios: default, fiat user, fiat partner, research all, domain credits held, OAuth, plan limits, genuine calendar recommendation/native preference.')
