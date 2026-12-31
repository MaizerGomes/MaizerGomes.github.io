// A sample USSD session that runs in the page. The menu, code and prices are made up.
{
  const CODE = '*000#';
  const t = (pt, en) => ({ pt, en });
  const events = [t('Concerto, sáb 20h', 'Concert, Sat 8 pm'), t('Jogo, dom 15h', 'Match, Sun 3 pm')];
  const nodes = {
    idle: { text: t(`Marque ${CODE}\ne prima Ligar.`, `Dial ${CODE}\nand press Call.`), idle: true },
    home: { text: t('Bilhetes (exemplo)\n1 Comprar bilhete\n2 Os meus bilhetes\n3 Pedir chamada', 'Tickets (sample)\n1 Buy a ticket\n2 My tickets\n3 Request a call'),
            options: { 1: 'event', 2: 'mine', 3: 'callback' } },
    event: { text: t(`Escolha o evento\n1 ${events[0].pt}\n2 ${events[1].pt}\n0 Voltar`, `Choose the event\n1 ${events[0].en}\n2 ${events[1].en}\n0 Back`),
             options: { 1: 'qty', 2: 'qty', 0: 'home' }, save: 'event' },
    qty: { text: t('Quantos bilhetes? (1 a 5)\n500 MT cada', 'How many tickets? (1 to 5)\n500 MT each'), input: v => /^[1-5]$/.test(v), next: 'pay', save: 'qty' },
    pay: { text: s => t(`${s.qty} bilhete(s): ${fmt(s.qty * 500)} MT\n1 Pagar com carteira móvel\n0 Cancelar`, `${s.qty} ticket(s): ${fmt(s.qty * 500)} MT\n1 Pay with mobile wallet\n0 Cancel`),
           options: { 1: 'paid', 0: 'cancelled' } },
    paid: { text: t('Vai receber o pedido da sua carteira móvel. Confirme lá com o seu PIN. O bilhete chega por SMS.', 'You will get a request from your mobile wallet. Confirm there with your PIN. The ticket arrives by SMS.'), end: true },
    cancelled: { text: t('Compra cancelada. Até breve.', 'Purchase cancelled. See you soon.'), end: true },
    mine: { text: t(`Tem 1 bilhete:\n${events[0].pt}\nCódigo AB12\n0 Voltar`, `You have 1 ticket:\n${events[0].en}\nCode AB12\n0 Back`), options: { 0: 'home' } },
    callback: { text: t('Vamos ligar-lhe para este número.\n1 Confirmar\n0 Voltar', 'We will call you on this number.\n1 Confirm\n0 Back'), options: { 1: 'thanks', 0: 'home' } },
    thanks: { text: t('Obrigado. Ligamos em breve.', 'Thank you. We will call you soon.'), end: true },
    bad: { text: t('Código errado.\nMarque ' + CODE, 'Wrong code.\nDial ' + CODE), idle: true }
  };
  const fmt = n => String(n).replace(/\B(?=(\d{3})+$)/g, ' ');
  const lang = () => document.documentElement.lang === 'en' ? 'en' : 'pt';
  const words = { pt: { invalid: 'Opção inválida.\n', send: 'Enviar', call: 'Ligar' }, en: { invalid: 'Invalid option.\n', send: 'Send', call: 'Call' } };
  const $ = id => document.getElementById(id);
  const screen = $('sim-text'), input = $('sim-input'), send = $('sim-send'), end = $('sim-end'), keys = $('sim-keys');
  let at = 'idle', state = {}, warn = false;

  const render = () => {
    const n = nodes[at];
    const text = typeof n.text === 'function' ? n.text(state) : n.text;
    screen.textContent = (warn ? words[lang()].invalid : '') + text[lang()];
    send.textContent = n.idle || n.end ? words[lang()].call : words[lang()].send;
    input.disabled = false;
    input.value = n.end ? '' : input.value;
  };
  const go = (to, value) => {
    const n = nodes[at];
    if (n.save) state[n.save] = n.save === 'qty' ? Number(value) : value;
    at = to; warn = false; input.value = ''; render();
  };
  const submit = () => {
    const n = nodes[at], v = input.value.trim();
    if (n.idle || n.end) {
      state = {};
      if (v === '' || v === CODE) go('home'); else go('bad');
      return;
    }
    if (n.input) { if (n.input(v)) go(n.next, v); else { warn = true; input.value = ''; render(); } return; }
    if (n.options && v in n.options) go(n.options[v], v);
    else { warn = true; input.value = ''; render(); }
  };
  keys.innerHTML = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '*', '0', '#'].map(k => `<button type="button" data-k="${k}" aria-label="${k}">${k}</button>`).join('');
  keys.addEventListener('click', e => {
    const k = e.target.closest('button')?.dataset.k;
    if (k) { input.value += k; input.focus(); }
  });
  send.addEventListener('click', submit);
  input.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); submit(); } });
  end.addEventListener('click', () => { at = 'idle'; state = {}; warn = false; input.value = ''; render(); });
  document.addEventListener('langchange', render);
  render();

  const copy = $('copy');
  copy?.addEventListener('click', async () => {
    const was = copy.textContent;
    try { await navigator.clipboard.writeText($('code-sample').textContent); copy.textContent = lang() === 'en' ? 'Copied' : 'Copiado'; }
    catch (e) { copy.textContent = lang() === 'en' ? 'Select and copy' : 'Seleccione e copie'; }
    setTimeout(() => copy.textContent = was, 2000);
  });
}
