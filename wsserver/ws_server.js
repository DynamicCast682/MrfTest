const WebSocket = require('ws');
const fs = require('fs');
const argv = require('minimist')(process.argv.slice(2));
const recordingPath = argv._.length ? argv._[0] : '/tmp/audio.raw';
const port = 8765

const test_input_file = 'test_input.raw';
let wstream;

let targetWsServer;

const targetWss = new WebSocket.Server({ port: 5600 });
targetWss.on('connection', (ws) => {
  console.log('Target WebSocket server received a connection');
  targetWsServer = ws;

  ws.on('message', (message) => {
    console.log(`Target WebSocket server received message of length ${message.length}`);
  });

  ws.on('close', (code, reason) => {
    console.log(`Target WebSocket server connection closed ${code}:${reason}`);
  });
});

console.log(`listening on port ${port}, writing incoming raw audio to file ${recordingPath}`);

const wss = new WebSocket.Server({ 
  port,
  handleProtocols: (protocols, req) => {
    console.log(protocols)
    return 'audio.drachtio.org';
  }
});
 
wss.on('connection', (ws, req) => {
  console.log(`received connection from ${req.connection.remoteAddress}`);
  
  ws.on('message',  (message) => {
    if (typeof message === 'string') {
      console.log(`received message: ${message}`);
    }
    else if (message instanceof Buffer) {
      console.log(`received buffer of length ${message.length}`);
      // ws.send(message)
      // if (targetWsServer && targetWsServer.readyState === WebSocket.OPEN) {
      //   const base64Message = message.toString('base64'); // Convert message to Base64
      //   console.log('sending base64 message: ', base64Message.length);
      //   targetWsServer.send(base64Message);
      // } else {
      //   console.error('Target WebSocket server is not open');
      // }
    }
  });

  ws.on('close', (code, reason) => {
    console.log(`socket closed ${code}:${reason}`);
    if (targetWsServer) {
      targetWsServer.close();
    }
  });
});

// setInterval(() => {
//   if (targetWsServer && targetWsServer.readyState === WebSocket.OPEN) {
//     targetWsServer.send('ssss');
//     console.log('sent test message to target WebSocket server');
//   } else {
//     console.error('Target WebSocket server is not open');
//   }
// }, 1000);