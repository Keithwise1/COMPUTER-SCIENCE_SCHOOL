import javax.swing.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

public class EMICalculator extends JFrame {
    private JTextField textField1;
    private JTextField textField2;
    private JTextField textField3;
    private JTextField textField4;
    private JCheckBox checkBox1;
    private JButton CalculatePaymentButton;
    private JButton ExitButton;
    private JPanel EMICalculator;

    public EMICalculator() {

        setContentPane(EMICalculator);
        setTitle("Loan EMI Calculator");
        setDefaultCloseOperation(EXIT_ON_CLOSE);
        setSize(350, 300);
        setLocationRelativeTo(null);
        setVisible(true);


        CalculatePaymentButton.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                calculateEMI();
            }
        });


        ExitButton.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                System.exit(0);
            }
        });

    }


    private void calculateEMI() {
        try {
            double loanAmount = Double.parseDouble(textField1.getText());
            int duration = Integer.parseInt(textField2.getText());
            double annualInterestRate = Double.parseDouble(textField3.getText());
            double monthlyInterestRate = (annualInterestRate / 12) / 100;

            // Calculate EMI
            double emi = (loanAmount * monthlyInterestRate * Math.pow(1 + monthlyInterestRate, duration)) /
                    (Math.pow(1 + monthlyInterestRate, duration) - 1);


            textField4.setText(String.format("%.2f", emi));
        } catch (NumberFormatException ex) {
            JOptionPane.showMessageDialog(this, "Please enter valid numbers", "Input Error", JOptionPane.ERROR_MESSAGE);
        }
    }

    public static void main(String[] args) {
        new EMICalculator();
    }
}
