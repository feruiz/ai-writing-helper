// Mede a leitura de um texto do Copydesk, para a etapa 4 (revisão do draft) e a etapa 5 (versão em outro idioma).
// Uso: node scripts/leitura.mjs [--en] "<pasta da criação>/03-Draft.md"
// O inglês vale com --en ou com "Idioma: en" no frontmatter.
// Português: Moreno e outros, "ALT: um software para análise de legibilidade de textos em
// Língua Portuguesa", 2022 (arXiv:2203.12135), equações 10 (Flesch) e 13 (Flesch-Kincaid).
// Inglês: Flesch (1948) e Kincaid e outros (1975), as fórmulas originais.
// A contagem de sílabas é aproximada: em português, cada vogal conta uma, menos a semivogal dos
// ditongos; em inglês, cada grupo de vogais conta uma, menos o "e" mudo do fim.
import { readFileSync } from 'node:fs';

const VOGAIS = 'aeiouáéíóúâêôãõàü';
const DITONGOS = ['ai','ei','oi','ui','au','eu','ou','iu','ãe','ão','õe','ãi','éi','ói','éu','áu'];

export function silabas(palavra) {
  let p = palavra.toLowerCase().replace(/[^a-záéíóúâêôãõàüç]/g, '');
  if (!p) return 0;
  p = p.replace(/([qg])u([eiéíê])/g, '$1$2').replace(/([qg])u([aoáãâóô])/g, '$1$2');
  let n = 0;
  for (let i = 0; i < p.length; i++) {
    if (!VOGAIS.includes(p[i])) continue;
    n++;
    if (i + 1 < p.length && DITONGOS.includes(p[i] + p[i + 1])) i++; // ditongo conta uma sílaba só
  }
  return Math.max(n, 1);
}

export function silabasEn(palavra) {
  let p = palavra.toLowerCase().replace(/[^a-z]/g, '');
  if (!p) return 0;
  if (p.length <= 3) return 1;
  p = p.replace(/(?:[^laeiouy]es|[^laeiouy]ed|[^laeiouy]e)$/, '').replace(/^y/, '');
  return Math.max((p.match(/[aeiouy]{1,2}/g) || []).length, 1);
}

export function limpar(md) {
  let t = md.replace(/^---\n[\s\S]*?\n---\n/, '');
  t = t.split(/\n---\n/)[0];                         // corta "Ficou de fora"
  t = t.replace(/```[\s\S]*?```/g, '');
  t = t.replace(/!\[[^\]]*\]\([^)]*\)/g, '');
  t = t.replace(/\[([^\]]+)\]\([^)]*\)/g, '$1');
  t = t.replace(/\[\[([^\]|]+\|)?([^\]]+)\]\]/g, '$2');
  t = t.replace(/==[^=]*==/g, '');
  t = t.replace(/[*_`]/g, '');
  t = t.replace(/^\s*\|.*\|\s*$/gm, '');            // tabelas ficam fora da medida
  return t;
}

const MARCA_LISTA = /^\s*(?:[-*+]|\d+[.)])\s+/;
const palavras = (s) => s.replace(MARCA_LISTA, '').match(/[A-Za-zÀ-ÿ0-9][A-Za-zÀ-ÿ0-9%.,'’-]*[A-Za-zÀ-ÿ0-9%]|[A-Za-zÀ-ÿ0-9]/g) || [];
// Cada item de lista conta como uma frase, mesmo sem ponto final.
const frases = (s) => s.split(/\n(?=\s*(?:[-*+]|\d+[.)])\s)/)
  .flatMap((item) => item.replace(MARCA_LISTA, '').split(/(?<=[.!?…]["”')\]]?)\s+(?=["“(]?[A-ZÀ-Ý0-9])/))
  .map((f) => f.trim()).filter((f) => palavras(f).length);

const INGLES = process.argv.includes('--en');
let ingles = INGLES;

function medir(texto) {
  const fs = frases(texto);
  const ps = palavras(texto);
  const sil = ps.reduce((a, p) => a + (ingles ? silabasEn(p) : silabas(p)), 0);
  const ppf = ps.length / fs.length, spp = sil / ps.length;
  return {
    palavras: ps.length, frases: fs.length,
    palavrasPorFrase: +ppf.toFixed(1), silabasPorPalavra: +spp.toFixed(2),
    flesch: Math.round(ingles ? 206.835 - 1.015 * ppf - 84.6 * spp : 227 - 1.04 * ppf - 72 * spp),
    kincaid: +(ingles ? 0.39 * ppf + 11.8 * spp - 15.59 : 0.36 * ppf + 10.4 * spp - 18).toFixed(1),
  };
}

const arquivo = process.argv.slice(2).find((a) => !a.startsWith('--'));
if (arquivo) {
  const bruto = readFileSync(arquivo, 'utf8');
  const fm = bruto.match(/^---\n([\s\S]*?)\n---\n/);
  if (fm && /^Idioma:\s*en\b/mi.test(fm[1])) ingles = true;
  const corpo = limpar(bruto);
  const blocos = corpo.split(/\n\s*\n/).map((b) => b.trim()).filter(Boolean);
  const paragrafos = blocos.filter((b) => !b.startsWith('#'));
  const autor = paragrafos.filter((b) => !b.startsWith('>'));
  const m = medir(autor.join('\n\n'));
  const total = palavras(paragrafos.join('\n\n').replace(/^>\s?/gm, '')).length;
  console.log(`TAMANHO · ${total} palavras no texto inteiro · ${m.palavras} sem as citações em bloco`);
  console.log(`IDIOMA · ${ingles ? 'inglês (Flesch-Kincaid original)' : 'português (Moreno e outros, 2022)'}`);
  console.log(`LEITURA (sem as citações em bloco) · ano escolar ${m.kincaid} · Flesch ${m.flesch} · ${m.frases} frases · ${m.palavrasPorFrase} palavras por frase · ${m.silabasPorPalavra} sílabas por palavra`);
  console.log('\nPARÁGRAFOS');
  paragrafos.forEach((b, i) => {
    const m = medir(b.replace(/^>\s?/gm, ''));
    console.log(`${String(i + 1).padStart(2)}${b.startsWith('>') ? ' (citação)' : ''} · ${m.palavras} palavras · ${m.frases} frases · ${m.palavrasPorFrase} por frase · ano ${m.kincaid} · "${b.replace(/^>\s?/, '').slice(0, 40)}..."`);
  });
  const todas = autor.flatMap((b) => frases(b)).map((f) => ({ n: palavras(f).length, f })).sort((a, b) => b.n - a.n);
  console.log('\nFRASES MAIS LONGAS');
  todas.slice(0, 5).forEach((x) => console.log(`${x.n} palavras · ${x.f}`));
  console.log(`\nFrases com 30 palavras ou mais: ${todas.filter((x) => x.n >= 30).length} de ${todas.length}`);
}
