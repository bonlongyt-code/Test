// ⚠️ Replace with your actual Bakong Relay Token (starts with rbk...)
const RELAY_TOKEN = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJkYXRhIjp7ImlkIjoiMjBiM2I3NGM3YjIxNDU0MCJ9LCJpYXQiOjE3ODIwNjA0NDksImV4cCI6MTc4OTgzNjQ0OX0.cMjkXo3haJb7R0m02MLqKYCcZ4M6j1ZIaRelhr9oKMk

'; 

async function createKhrQR() {
    const response = await fetch('https://api.bakongrelay.com/v1/khqr/create', {
        method: 'POST',
        headers: {
            'Authorization': `Bearer ${RELAY_TOKEN}`,
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            account_id: 'phalthaibonlong@aba',   // Your Bakong Account ID for KHR
            merchant_name: 'phal thaibonlong',
            merchant_city: 'Phnom Penh',
            amount: ,                  // Amount in Riel
            currency: 'usd',               // Explicitly KHR
            store_label: 'My Store',
            bill_number: 'TRX998877',
            static: false
        })
    });

    const result = await response.json();
    
    // This gives you the raw QR string data and the MD5 hash
    console.log("QR String:", result.data.qrString);
    console.log("Transaction MD5:", result.data.md5);
    
    return result.data;
}
