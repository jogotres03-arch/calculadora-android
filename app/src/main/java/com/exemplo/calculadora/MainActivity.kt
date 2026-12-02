package com.exemplo.calculadora

import android.os.Bundle
import android.view.View
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity

class MainActivity : AppCompatActivity() {

    private lateinit var display: TextView
    private var valorAtual = "0"
    private var valorAnterior: Double? = null
    private var operadorAnterior: String? = null
    private var aguardandoNovoNumero = false

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        display = findViewById(R.id.display)

        // Números
        setNumberClickListener(R.id.btn0, "0")
        setNumberClickListener(R.id.btn1, "1")
        setNumberClickListener(R.id.btn2, "2")
        setNumberClickListener(R.id.btn3, "3")
        setNumberClickListener(R.id.btn4, "4")
        setNumberClickListener(R.id.btn5, "5")
        setNumberClickListener(R.id.btn6, "6")
        setNumberClickListener(R.id.btn7, "7")
        setNumberClickListener(R.id.btn8, "8")
        setNumberClickListener(R.id.btn9, "9")
        setNumberClickListener(R.id.btnPonto, ".")

        // Operadores
        setOperatorClickListener(R.id.btnSomar, "+")
        setOperatorClickListener(R.id.btnSubtrair, "-")
        setOperatorClickListener(R.id.btnMultiplicar, "*")
        setOperatorClickListener(R.id.btnDividir, "/")
        setOperatorClickListener(R.id.btnPorcentagem, "%")

        // Igual e Limpar
        findViewById<Button>(R.id.btnIgual).setOnClickListener { calcular() }
        findViewById<Button>(R.id.btnLimpar).setOnClickListener { limpar() }
    }

    private fun setNumberClickListener(buttonId: Int, numero: String) {
        findViewById<Button>(buttonId).setOnClickListener { adicionarNumero(numero) }
    }

    private fun setOperatorClickListener(buttonId: Int, operador: String) {
        findViewById<Button>(buttonId).setOnClickListener { adicionarOperador(operador) }
    }

    private fun adicionarNumero(numero: String) {
        if (aguardandoNovoNumero) {
            valorAtual = numero
            aguardandoNovoNumero = false
        } else {
            if (valorAtual == "0" && numero != ".") {
                valorAtual = numero
            } else if (numero == "." && valorAtual.contains(".")) {
                return
            } else {
                valorAtual += numero
            }
        }
        atualizarDisplay()
    }

    private fun adicionarOperador(operador: String) {
        if (valorAnterior != null && operadorAnterior != null && !aguardandoNovoNumero) {
            calcular()
        }
        valorAnterior = valorAtual.toDouble()
        operadorAnterior = operador
        aguardandoNovoNumero = true
    }

    private fun calcular() {
        if (valorAnterior == null || operadorAnterior == null || aguardandoNovoNumero) return

        val atual = valorAtual.toDouble()
        var resultado: Double

        when (operadorAnterior) {
            "+" -> resultado = valorAnterior!! + atual
            "-" -> resultado = valorAnterior!! - atual
            "*" -> resultado = valorAnterior!! * atual
            "/" -> {
                if (atual == 0.0) {
                    valorAtual = "Erro"
                    atualizarDisplay()
                    resetar()
                    return
                }
                resultado = valorAnterior!! / atual
            }
            "%" -> resultado = valorAnterior!! % atual
            else -> return
        }

        // Formatar resultado: remover .0 desnecessário
        valorAtual = if (resultado == resultado.toLong()) {
            resultado.toLong().toString()
        } else {
            String.format("%.10f", resultado).replace(Regex("0+$"), "").replace(Regex("\\.$"), "")
        }

        atualizarDisplay()
        valorAnterior = null
        operadorAnterior = null
        aguardandoNovoNumero = true
    }

    private fun limpar() {
        valorAtual = "0"
        valorAnterior = null
        operadorAnterior = null
        aguardandoNovoNumero = false
        atualizarDisplay()
    }

    private fun resetar() {
        valorAnterior = null
        operadorAnterior = null
        aguardandoNovoNumero = true
    }

    private fun atualizarDisplay() {
        display.text = if (valorAtual.length > 12) {
            try {
                valorAtual.toDouble().toString()
            } catch (e: Exception) {
                valorAtual
            }
        } else {
            valorAtual
        }
    }
}