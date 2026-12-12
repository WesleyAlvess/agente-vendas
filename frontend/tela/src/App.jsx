import { useState } from "react";

export default function App() {
  const [texto, setTexto] = useState("");
  const [mensagens, setMensagens] = useState([]);
  const [carregando, setCarregando] = useState(false);

  function adicionar(autor, conteudo) {
    setMensagens((m) => [...m, { autor, texto: conteudo }]);
  }

  async function enviar(e) {
    e.preventDefault();
    if (!texto.trim()) return;
    adicionar("Você", texto);
    setTexto("");
    setCarregando(true);
    try {
      const res = await fetch("/perguntar", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ texto }),
      });
      if (!res.ok) throw new Error();
      const dados = await res.json();
      adicionar("Agente", dados.resposta);
    } catch {
      adicionar("Agente", "Não consegui responder.");
    } finally {
      setCarregando(false);
    }
  }

  return (
    <main>
      <h1>Assistente de vendas</h1>
      {mensagens.map((msg, i) => (
        <p key={i}>
          <b>{msg.autor}:</b> {msg.texto}
        </p>
      ))}
      {carregando && <p>Pensando...</p>}
      <form onSubmit={enviar}>
        <input value={texto} onChange={(e) => setTexto(e.target.value)} />
        <button disabled={carregando}>Enviar</button>
      </form>
    </main>
  );
}
