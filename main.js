const Srf = require('drachtio-srf');
const srf = new Srf();

srf.connect({
  host: '127.0.0.1',
  port: 9021,
  secret: 'cymru'
});

srf.on('connect', async () => {
  console.log('Connected to Drachtio server');

  try {
    await srf.register({
      proxy: 'sip:ip.beeline.ru', // Beeline SIP proxy
      contact: 'sip:SIP02SZUU041YB@127.0.0.1:5060', // Replace with your local SIP contact
      expires: 3600, // Registration expiration time in seconds
      headers: {
        Authorization: 'Basic ' + Buffer.from('SIP02SZUU041YB@ip.beeline.ru:asyUIjh58H!').toString('base64') // Beeline credentials
      }
    });
    console.log('Successfully registered with Beeline');
  } catch (err) {
    console.error('Failed to register with Beeline:', err);
  }
});

// Domain: ip.beeline.ru
// SIP User ID: SIP02SZUU041YB
// Authorization User ID: SIP02SZUU041YB@ip.beeline.ru
// SIP proxy: ip.beeline.ru
// пароль: asyUIjh58H!

srf.on('invite', async (req, res) => {
  try {
    const dialog = await res.send(200, {
      headers: {
        'Contact': req.get('Contact')
      }
    });
    console.log('Call accepted and dialog established');

    dialog.on('destroy', () => {
      console.log('Call ended');
    });
  } catch (err) {
    console.error('Failed to accept call:', err);
    res.send(500, { reason: 'Internal Server Error' });
  }
});

