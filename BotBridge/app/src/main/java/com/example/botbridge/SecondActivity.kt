package com.example.botbridge

import MqttHelper
import android.content.Intent
import android.os.Bundle
import android.util.Log
import android.widget.Button
import androidx.activity.ComponentActivity

class SecondActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.second_activity)

        // Inizializzazione MQTT Helper
        val mqttHelper = MqttHelper(applicationContext, "tcp://192.168.0.116:1883")
        mqttHelper.connect()

        // Aggiungi un blocco try-catch per ogni bottone per catturare eccezioni
        try {

            val button1 = findViewById<Button>(R.id.button1)
            button1.setOnClickListener {
                Log.d("MQTT", "Button 1 clicked")
                mqttHelper.publishMessage("knife", 1, "connection/topic")
                val intent = Intent(this, WaitActivity::class.java)
                startActivity(intent)
            }

            val button2 = findViewById<Button>(R.id.button2)
            button2.setOnClickListener {
                Log.d("MQTT", "Button 2 clicked")
                mqttHelper.publishMessage("fork", 1, "connection/topic")
                val intent = Intent(this, WaitActivity::class.java)
                startActivity(intent)
            }

            val button3 = findViewById<Button>(R.id.button3)
            button3.setOnClickListener {
                Log.d("MQTT", "Button 3 clicked")
                mqttHelper.publishMessage("spoon", 1, "connection/topic")
                val intent = Intent(this, WaitActivity::class.java)
                startActivity(intent)
            }

            val button5 = findViewById<Button>(R.id.button5)
            button5.setOnClickListener {
                Log.d("MQTT", "Button 5 clicked")
                mqttHelper.publishMessage("scissor", 1, "connection/topic")
                val intent = Intent(this, WaitActivity::class.java)
                startActivity(intent)
            }

            val button6 = findViewById<Button>(R.id.button6)
            button6.setOnClickListener {
                Log.d("MQTT", "Button 6 clicked")
                mqttHelper.publishMessage("remote", 1, "connection/topic")
                val intent = Intent(this, WaitActivity::class.java)
                startActivity(intent)
            }

            val button7 = findViewById<Button>(R.id.button7)
            button7.setOnClickListener {
                Log.d("MQTT", "Button 7 clicked")
                mqttHelper.publishMessage("mouse", 1, "connection/topic")
                val intent = Intent(this, WaitActivity::class.java)
                startActivity(intent)
            }
        } catch (e: Exception) {
            Log.e("MQTT", "Error in button setup: ${e.message}")
        }
    }
}
