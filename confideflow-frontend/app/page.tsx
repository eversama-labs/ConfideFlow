'use client'; // This page runs in the browser so it can use fetch and React state.

import { useState } from 'react';

// A single chat message stored on the client.
type Message = {
  text: string;
  // true = sent by the local user, false = received from the server.
  fromMe: boolean;
};

export default function Home() {
  // Holds the list of chat messages shown in the UI.
  const [messages, setMessages] = useState<Message[]>([]);

  // Holds the current value of the text input.
  const [input, setInput] = useState('');

  // true while waiting for the server to respond.
  const [loading, setLoading] = useState(false);

  // Holds any error message to show the user.
  const [error, setError] = useState<string | null>(null);

  const send = async (event: React.FormEvent) => {
    event.preventDefault();
    if (!input.trim()) return;

    const userText = input;
    const userMessage = { text: userText, fromMe: true };

    const history = messages.map((msg) => ({
      role: msg.fromMe ? 'user' : 'assistant',
      content: msg.text,
    }));

    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setError(null);
    setLoading(true);

    try {
      const response = await fetch('http://localhost:8000/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ chat_input: userText, history }),
      });

      if (!response.ok) {
        throw new Error(`Server returned ${response.status}`);
      }

      const data = await response.json();
      setMessages((prev) => [...prev, { text: data.reply, fromMe: false }]);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Something went wrong');
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="p-6 max-w-xl mx-auto">
      <h1 className="text-xl font-bold mb-4">ConfideFlow</h1>

      <p>Welcome to ConfideFlow :)</p>
      <p>Let's get things off your mind!</p>

      {error && <p className="text-sm text-red-600 mb-2">Error: {error}</p>}

      <form onSubmit={send} className="flex gap-2 mb-4">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Type a message..."
          className="flex-1 border rounded px-3 py-2"
        />
        <button
          type="submit"
          disabled={loading}
          className="px-4 py-2 bg-blue-600 text-white rounded disabled:opacity-50"
        >
          {loading ? 'Sending...' : 'Send'}
        </button>
      </form>

      <ul className="space-y-1">
        {messages.map((msg, i) => (
          <li
            key={i}
            className={msg.fromMe ? 'text-right text-blue-700' : 'text-left text-gray-800'}
          >
            {msg.fromMe ? 'You: ' : 'Server: '}{msg.text}
          </li>
        ))}
      </ul>
    </main>
  );
}
