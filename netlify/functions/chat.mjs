export default async (request) => {
  if (request.method !== "POST") {
    return Response.json({ error: "Method not allowed" }, { status: 405 });
  }

  const apiKey = Netlify.env.get("GEMINI_API_KEY");
  if (!apiKey) {
    return Response.json({ error: "GEMINI_API_KEY is not configured" }, { status: 500 });
  }

  let body;
  try {
    body = await request.json();
  } catch {
    return Response.json({ error: "Invalid JSON" }, { status: 400 });
  }

  const message = typeof body.message === "string" ? body.message.trim().slice(0, 4000) : "";
  if (!message) {
    return Response.json({ error: "Message is required" }, { status: 400 });
  }

  const history = Array.isArray(body.history)
    ? body.history.slice(-12).filter((item) =>
        item &&
        ["user", "assistant"].includes(item.role) &&
        typeof item.text === "string"
      ).map((item) => ({
        role: item.role === "assistant" ? "model" : "user",
        parts: [{ text: item.text.slice(0, 4000) }],
      }))
    : [];

  const model = "gemini-2.5-flash";
  const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${encodeURIComponent(apiKey)}`;

  try {
    const geminiResponse = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        systemInstruction: {
          parts: [{
            text: "Jsi JARVIS, osobní český hlasový a textový AI asistent. Odpovídej stručně, užitečně a srozumitelně. Nemáš přístup k ovládání fyzického počítače ani k souborům uživatele, pokud to samostatná aplikace výslovně neumožní.",
          }],
        },
        contents: [...history, { role: "user", parts: [{ text: message }] }],
        generationConfig: {
          temperature: 0.7,
          maxOutputTokens: 1024,
        },
      }),
    });

    if (!geminiResponse.ok) {
      const detail = await geminiResponse.text();
      console.error("Gemini API error", geminiResponse.status, detail);
      return Response.json({ error: "Gemini API request failed" }, { status: 502 });
    }

    const data = await geminiResponse.json();
    const reply = data.candidates?.[0]?.content?.parts?.map((part) => part.text || "").join("")?.trim();
    if (!reply) {
      return Response.json({ error: "Gemini returned no answer" }, { status: 502 });
    }

    return Response.json({ reply });
  } catch (error) {
    console.error(error);
    return Response.json({ error: "Server-side request failed" }, { status: 502 });
  }
};
