/* Decision machine in the browser: asks the questions of one decision tree and shows the advice.
   `explore` and `combine` do the same as the functions with those names in
   00-system/validation/decision_engine.py; a test compares them for every combination of answers.
   The answers live in the part of the address after '#', which a browser does not send to the server. */
(function () {
  'use strict';
  var UNKNOWN = 'unknown';

  function holds(test, value) {
    if ('equals' in test) return value === test.equals;
    if ('not_equals' in test) return value !== test.not_equals;
    if ('in' in test) return test['in'].indexOf(value) >= 0;
    if ('at_least' in test) return value >= test.at_least;
    return value <= test.at_most;
  }

  function key(value) { return value === true ? 'yes' : value === false ? 'no' : String(value); }

  // Every route the facts allow: one, or more where a fact is unknown.
  function explore(logic, facts) {
    function walk(id, facts, assumed, path, found) {
      while (id) {
        var node = logic.nodes[id], value = facts[node.fact];
        if (value === undefined) return [{ path: path, outcomes: found, stop: id }];
        if (value === UNKNOWN) {
          var routes = new Map();
          logic.facts[node.fact].candidates.forEach(function (candidate) {
            var next = Object.assign({}, facts), with_ = assumed.concat(node.fact);
            next[node.fact] = candidate;
            walk(id, next, with_, path, found).forEach(function (r) {
              var k = JSON.stringify(r.path.map(function (s) { return [s.node, s.answer]; }));
              if (!routes.has(k)) routes.set(k, r);
            });
          });
          return Array.from(routes.values());
        }
        var answer = key(node.test ? holds(node.test, value) : value), target = node.answers[answer];
        path = path.concat({ node: id, fact: node.fact, question: node.question, answer: target.label, assumed: assumed.indexOf(node.fact) >= 0 });
        id = target.next || null;
        if (target.outcome) {
          found = found.concat({ id: target.outcome, steps: path.length });
          id = logic.outcomes[target.outcome].next || null;
        }
      }
      return [{ path: path, outcomes: found, stop: null }];
    }
    return walk(logic.start, facts, [], [], []);
  }

  // What the routes have in common; `only_if` is empty when an outcome holds whatever the unknown facts are.
  function combine(routes) {
    var outcomes = new Map(), stops = [];
    routes.forEach(function (r) {
      r.outcomes.forEach(function (o) {
        if (!outcomes.has(o.id)) outcomes.set(o.id, { id: o.id, routes: 0, only_if: [] });
        var known = outcomes.get(o.id);
        known.routes += 1;
        var needs = r.path.slice(0, o.steps).filter(function (s) { return s.assumed; })
          .map(function (s) { return { fact: s.fact, question: s.question, answer: s.answer }; });
        if (!known.only_if.some(function (n) { return JSON.stringify(n) === JSON.stringify(needs); })) known.only_if.push(needs);
      });
      if (r.stop && stops.indexOf(r.stop) < 0) stops.push(r.stop);
    });
    return {
      outcomes: Array.from(outcomes.values()).map(function (o) {
        return { id: o.id, only_if: o.routes === routes.length ? [] : o.only_if };
      }),
      stops: stops
    };
  }

  if (typeof module !== 'undefined') { module.exports = { explore: explore, combine: combine }; return; }

  // ------------------------------------------------------------------ page
  function el(tag, attrs, children) {
    var e = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      if (k === 'onclick') e.addEventListener('click', attrs[k]); else e.setAttribute(k, attrs[k]);
    });
    [].concat(children || []).forEach(function (c) { if (c) e.append(c); });
    return e;
  }

  document.addEventListener('DOMContentLoaded', function () {
    var machine = document.getElementById('machine');
    var logic = JSON.parse(document.getElementById('decision-data').textContent);
    var root = document.querySelector('meta[name="akg-root"]').content;
    var moved = false;   // move the focus only after the visitor did something

    function read(fact, text) {
      var spec = logic.facts[fact];
      if (!spec) return undefined;
      if (text === UNKNOWN) return UNKNOWN;
      if (spec.type === 'boolean') return text === 'yes' ? true : text === 'no' ? false : undefined;
      if (spec.type === 'choice') return spec.answers.indexOf(text) >= 0 ? text : undefined;
      var n = text.trim() === '' ? NaN : Number(text);
      return isFinite(n) && !(n < spec.min) && !(n > spec.max) ? n : undefined;
    }
    function answers() {   // [[fact, value]] in the order they were given
      return Array.from(new URLSearchParams(location.hash.slice(1))).map(function (p) { return [p[0], read(p[0], p[1])]; })
        .filter(function (p) { return p[1] !== undefined; });
    }
    function go(list) {
      moved = true;
      var next = new URLSearchParams(list.map(function (p) { return [p[0], key(p[1])]; })).toString();
      if (next === location.hash.slice(1)) render(); else location.hash = next;
    }
    function say(fact, value) {
      var spec = logic.facts[fact];
      if (value === UNKNOWN) return 'I don’t know';
      if (spec.type === 'number') return value + ' ' + spec.unit;
      return spec.type === 'choice' ? spec.values[value] : value ? 'Yes' : 'No';
    }
    function link(o) { return o.href ? el('a', { href: root + o.href }, o.title) : document.createTextNode(o.title); }
    function points(title, items) {
      return items && items.length ? [el('p', { 'class': 'points-title' }, title), el('ul', {}, items.map(function (t) { return el('li', {}, t); }))] : [];
    }

    function askFor(fact, given) {
      var spec = logic.facts[fact];
      function answer(value) { return function () { go(given.concat([[fact, value]])); }; }
      var head = el('h2', { id: 'question', tabindex: '-1' }, spec.question), controls;
      if (spec.type === 'number') {
        var limits = [spec.min !== undefined ? 'from ' + spec.min : '', spec.max !== undefined ? 'to ' + spec.max : ''].filter(Boolean).join(' ');
        var input = el('input', { id: 'number', type: 'number', step: 'any', required: '', inputmode: 'decimal' });
        ['min', 'max'].forEach(function (k) { if (spec[k] !== undefined) input.setAttribute(k, spec[k]); });
        controls = el('form', { 'class': 'answers' }, [el('label', { 'for': 'number' }, 'Number of ' + spec.unit + (limits ? ' (' + limits + ')' : '')), input,
          el('button', { 'class': 'btn btn-primary', type: 'submit' }, 'Next')]);
        controls.addEventListener('submit', function (ev) { ev.preventDefault(); answer(Number(input.value))(); });
      } else {
        controls = el('div', { 'class': 'answers', role: 'group', 'aria-labelledby': 'question' }, spec.answers.map(function (a) {
          var value = read(fact, a);
          return el('button', { 'class': 'btn btn-primary', type: 'button', onclick: answer(value) }, say(fact, value));
        }));
      }
      controls.append(el('button', { 'class': 'btn btn-secondary', type: 'button', onclick: answer(UNKNOWN) }, 'I don’t know'));
      return el('section', { 'class': 'question', 'aria-labelledby': 'question' }, [el('p', { 'class': 'eyebrow' }, 'Question ' + (given.length + 1)), head, controls]);
    }

    function option(o) {
      return el('li', {}, [el('h4', {}, link(o)), el('p', { 'class': 'muted' }, o.trust), o.summary ? el('p', {}, o.summary) : null]
        .concat(points('Downsides', o.disadvantages), points('Risks', o.risks)));
    }
    function advice(outcome) {
      var o = logic.outcomes[outcome.id], parts = [el('h3', {}, o.label)];
      outcome.only_if.forEach(function (needs, i) {
        parts.push(el('div', { 'class': 'only-if' }, [el('p', {}, i ? 'Or if:' : 'Only if:'),
          el('ul', {}, needs.map(function (s) { return el('li', {}, [s.question + ' ', el('strong', {}, s.answer)]); }))]));
      });
      if (o.options.length) parts.push(el('ol', { 'class': 'options' }, o.options.map(option)));
      o.avoid.forEach(function (a) {
        parts.push(el('div', { 'class': 'notice' }, [el('p', {}, ['Avoid: ', link(a)])].concat(points('Leads to', a.consequences), points('Instead', a.remediation))));
      });
      return el('section', { 'class': 'outcome' }, parts);
    }

    function render() {
      var given = answers(), result = combine(explore(logic, Object.fromEntries(given)));
      var parts = [];
      if (result.stops.length) parts.push(askFor(logic.nodes[result.stops[0]].fact, given));
      else {
        var depends = result.outcomes.some(function (o) { return o.only_if.length; });
        parts.push(el('section', { 'class': 'advice', 'aria-labelledby': 'advice' }, [
          el('p', { 'class': 'eyebrow' }, 'Advice'),
          el('h2', { id: 'advice', tabindex: '-1' }, depends ? 'It depends on what you do not know yet' : 'What fits your situation')]
          .concat(result.outcomes.map(advice), el('p', { 'class': 'muted' }, (logic.draft ? 'This is advice from draft knowledge that no architect has approved. ' : 'This is advice. ') + logic.decided_by + ' takes the decision.'))));
      }
      if (given.length) {
        parts.push(el('section', { 'class': 'given', 'aria-labelledby': 'given' }, [el('h2', { id: 'given' }, 'Your answers'),
          el('ol', {}, given.map(function (p, i) {
            var q = logic.facts[p[0]].question;
            return el('li', {}, [el('span', {}, q), ' ', el('strong', {}, say(p[0], p[1])), ' ',
              el('button', { type: 'button', 'class': 'link-button', 'aria-label': 'Change the answer to: ' + q, onclick: function () { go(given.slice(0, i)); } }, 'Change')]);
          })),
          el('button', { type: 'button', 'class': 'btn btn-secondary', onclick: function () { go([]); } }, 'Start again')]));
      }
      machine.replaceChildren.apply(machine, parts);
      if (moved) { var h = document.getElementById(result.stops.length ? 'question' : 'advice'); h.focus({ preventScroll: true }); machine.scrollIntoView({ block: 'start' }); }
    }

    window.addEventListener('hashchange', function () { moved = true; render(); });
    document.getElementById('whole-tree').open = false;
    machine.hidden = false;
    render();
  });
})();
