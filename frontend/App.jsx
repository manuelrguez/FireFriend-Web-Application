import { useEffect, useState, useRef } from 'react'
/*import ParticlesBackground from './ParticlesBackground';*/

// ejecutar frontend -> npm run dev


function App(){

  const [messages, setMessages] = useState([

    { type: 'system', text: 'Hola, ¿en qué puedo ayudarte?'}
  ])

  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [thinkingText, setThinkingText] = useState('')
  const chatWindowRef = useRef(null);   // referencia al contenedor del chat

  const thinkingPhrases = [

    "Pensando la respuesta...",
    "Consultando datos...",
    "Dándole vueltas al asunto...",
    "Procesando información...",
  ];

  // Función para convetir **texto** en negrita
  const parseBoldText = (text) => {

    return text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
  };

  // Función para obtener la marca de tiempo en formato HH:MM
  const getTimestamp = () => {

    return new Date().toLocaleTimeString('es-ES', {
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit',
      hour12: false,
    });
  };

  // Función para desplazar el chat al final
  const scrollToBottom = () => {

    if (chatWindowRef.current) {

      chatWindowRef.current.scrollTop = chatWindowRef.current.scrollHeight;
    }
  }



    const sendMessage = async () => {

    if (!input.trim() || isLoading) return

    const userMessage = { type: 'user', text: input.trim(), timestamp: getTimestamp() }
    setMessages(prev => [...prev, userMessage])
    setInput('')

    const random = thinkingPhrases[Math.floor(Math.random() * thinkingPhrases.length)];
    setThinkingText(random);
    setIsLoading(true);


    try {

      const response = await fetch('http://127.0.0.1:8000/consulta', {

        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ consulta: userMessage.text })
      })

      const data = await response.json()

      const botMessage = { type: 'bot', text: data.respuesta }

      const subexpertMessage = data.subexpertos.slice(0, 3).map((sub, index) => ({
        type: 'subexperto',
        content: {
          index: index + 1,
          tipo: sub.tipo,
          score: sub.score.toFixed(4),
          texto: sub.texto,
          //timestamp: index === Array.length -1 ? getTimestamp() : null
        }
        //text: `#${index + 1} | Subexperto: ${sub.tipo} | Score: ${sub.score.toFixed(4)}\nInformación extraída de texto ${sub.texto}`
      }))

      const timestampMessage = {

        type: 'timestamp',
        text: getTimestamp()
      }
      
      setMessages(prev=> [...prev, botMessage, ...subexpertMessage, timestampMessage])
    } catch (error) {
      setMessages(prev => [...prev, {type: 'bot', text: 'Ha surgido un error al contactar con el sistema.'}])
    } finally {
      setIsLoading(false)
    }
  }

    useEffect(() => {
    // Último mensaje añadido
    const lastMessage = messages[messages.length - 1];

    // Desplazar al final solo para mensajes de usuario o cuando está cargando
    if (lastMessage && lastMessage.type === 'user') {
      scrollToBottom();
    }
    if (isLoading) {
      scrollToBottom();
    }
    // No hacer scroll para mensajes de bot o subexpertos
  }, [messages, isLoading]);

  const handleKeyDown = (e) => {

    if (e.key === 'Enter') sendMessage()
  }

  return (

   <div className='main-container'>
    {/*<ParticlesBackground />*/}
    <h1 className='app-title'>
      <span className='fire-icon'>🔥</span>FireFriend
    </h1>
      <div className='chat-container'>
        <div className='chat-window' ref={chatWindowRef}>
          {messages.map((msg, index) => {
            if (msg.type === 'subexperto') {
              return (
                <div key={index} className="subexperto-card">
                  <div className="subexperto-header">#{msg.content.index} | Subexperto: <strong>{msg.content.tipo}</strong></div>
                  <div className="subexperto-score">Score: <span>{msg.content.score}</span></div>
                  <div className="subexperto-text">Texto fuente:<br/><em>{msg.content.texto}</em></div>
                </div>
              )
            }

            if (msg.type === 'timestamp'){

              return (
                <div key={index} className='timestamp-block'>Enviado a las {msg.text}</div>
              );
            }

            return (
              <div key={index} className={`message ${msg.type}`}>
                {msg.type === 'bot' ? (
                  <span dangerouslySetInnerHTML={{ __html: parseBoldText(msg.text)}} />
                ) : (
                  msg.text
                )}
                {msg.timestamp && (
                  <div className='timestamp'>Enviado a las {msg.timestamp}</div>
                )}
              </div>
            )
          })}
          {isLoading && (
            <div className='message bot loading-message'>
              <span className='loader-icon'/>
              <span>{thinkingText}</span>
            </div>
          )}
        </div>
        <div className='chat-input'>
          <input
            type="text"
            value={input}
            onChange={e => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder='Escribe tu consulta...'
            disabled={isLoading}
          />
          <button onClick={sendMessage} disabled={isLoading || !input.trim()}>Enviar</button>
        </div>
      </div>
   </div>    
  )
}


export default App


