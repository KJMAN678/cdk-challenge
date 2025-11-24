exports.handler = async function(event, context) {
    console.log("Lambda function invoked");
    console.log("Event: ", event);
  
    return {
      statusCode: 200,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        message: "Hello from Node.js Lambda!",
      }),
    };
  };
