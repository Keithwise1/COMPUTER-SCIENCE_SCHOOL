import javax.swing.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

public class AddingMarksGUI extends JFrame {

    private JTextField textField1;
    private JTextField textField2;
    private JTextField textField3;
    private JTextField textField4;
    private JTextField textField5;
    private JTextField textField6;
    private JTextField textField7;
    private JTextField textField8;
    private JPanel AddingMarksGUI;
    private JButton CALCULATEButton;

    public AddingMarksGUI() {
        setContentPane(AddingMarksGUI);
        setTitle("Adding Marks GUI");
        setDefaultCloseOperation(EXIT_ON_CLOSE);
        setSize(300, 200);
        setLocationRelativeTo(null);
        setVisible(true);

        CALCULATEButton.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                try {
                    int score2211, score2212, score2213, tot;
                    double avg;

                    // Parse the scores from text fields
                    score2211 = Integer.parseInt(textField1.getText());
                    score2212 = Integer.parseInt(textField2.getText());
                    score2213 = Integer.parseInt(textField3.getText());

                    // Check if the scores are within the valid range (0-100)
                    if (score2211 < 0 || score2211 > 100 || score2212 < 0 || score2212 > 100 || score2213 < 0 || score2213 > 100) {
                        JOptionPane.showMessageDialog(null, "Error: Marks must be between 0 and 100", "Invalid Input", JOptionPane.ERROR_MESSAGE);
                        return;
                    }

                    // Calculate the total and average
                    tot = score2211 + score2212 + score2213;
                    textField4.setText(String.valueOf(tot));

                    avg = tot / 3.0;
                    textField5.setText(String.valueOf(avg));

                    // Determine the grade based on the average
                    if (avg >= 70) {
                        textField6.setText("A");
                    } else if (avg >= 60) {
                        textField6.setText("B");
                    } else if (avg >= 50) {
                        textField6.setText("C");
                    } else if (avg >= 40) {
                        textField6.setText("D");
                    } else {
                        textField6.setText("F");
                    }
                } catch (NumberFormatException ex) {
                    // Handle invalid number input (non-integer values)
                    JOptionPane.showMessageDialog(null, "Error: Please enter valid numbers for marks", "Invalid Input", JOptionPane.ERROR_MESSAGE);
                }
            }
        });
    }

    public static void main(String[] args) {
        new AddingMarksGUI();
    }
}
