> [[index|Wiki]] | [[summary|Summary]]

# Theta: A Foundation Model of Neural Networks — Beginner

Theta is a computer program.
It works on other computer programs.
Those programs are neural networks.
A neural network learns from examples.
It contains many numbers.
Those numbers are called weights.
Changing weights changes what the network does.
Changing weights to do a task better is training.
Theta reads and writes the weights of neural networks.
Theta learns from finished neural networks, not mainly from text or images.

## What is this about?

Theta is a foundation model.
A foundation model is trained first on many examples.
It is then used for several tasks.
Theta was trained on 50,000 finished neural networks.
Those networks came from Hugging Face.
Hugging Face is a website where people share models.
The authors started with more than 3.2 million shared models.
They kept 50,000 models.
They removed unsafe models.
They kept models with licenses for commercial use.
The models covered text, images, audio, and other types.
Theta has three sizes: Theta-200M, Theta-1B, and Theta-3B.
Theta-3B is the largest size.
Theta was first trained without labels.
A label is a correct answer given during training.
Its first training task was only to rebuild weights.

## Why does it matter?

Training a good neural network takes much time and computer power.
People asked if one model could edit or create another model.
A large language model can read weights written as text.
A large language model is a neural network trained on much text.
Reading weights as text costs about two text units per weight.
A text unit is called a token in language models.
Repairing one car-driving model used 355,000 tokens.
Reading 800 million weights as text would cost far more.
Theta reads weights directly as numbers.
This avoids the high cost of reading weights as text.
Theta puts many different models into one shared method.
That method was tested for search, rebuilding, and training.
Search here means finding a model with similar numbers.
Rebuilding means making weights again from a smaller form.

## How does it work (in plain steps)?

1. The authors collected 50,000 finished models.
2. They cut weights into groups of 256 weights.
A group of 256 weights is called a token in this paper.
3. An encoder reads each token.
An encoder converts numbers into a smaller form.
4. The encoder converts 256 numbers into 128 numbers.
The smaller form is called the latent form.
Latent means hidden in this context.
The form is two times smaller than the token.
5. A decoder converts the latent form back into weights.
A decoder is the part that does this conversion.
6. Theta learns to make rebuilt weights match original weights.
7. Theta used about 170 billion weight tokens in training.
8. Theta-200M, Theta-1B, and Theta-3B used the same method.
9. Theta averages latent forms to make one list for a model.
This list is called an embedding.
An embedding represents a whole model as numbers.
Similar models have similar embeddings.
10. Theta can rebuild a model from its latent form.
11. Theta can adjust the latent form in small steps.
This adjustment is called latent refinement.
Refinement makes the rebuilt model closer to the original.
12. Theta can help train a new model through its latent form.
Adam is a standard training method.
Adam updates numbers in small steps.
In the test, Adam updated latent numbers, not weights directly.
Theta itself was not changed during the test.
A shell constraint kept latent numbers near a set size.
Shell constraint is the paper name for this size rule.

## Where can this be used?

Theta can help find a similar model.
For Theta-3B, the most similar model had the same type of work 94.3% of the time.
Type of work means the main task or data type.
Theta can make a form that is two times smaller.
It can rebuild the model from that form.
The rebuilt model is not exact.
Ten adjustment steps can improve the rebuilt model.
For one image model, accuracy rose from 60.4% to 67.4%.
Accuracy means the share of correct answers.
Theta can train some small models in fewer steps.
One small image model reached 66% accuracy in 2,822 steps.
Adam on its weights needed 7,934 steps for the same result.
A step is one update during training.
Fewer steps did not yet mean less time.
Each latent step took 5 to 35 times longer than an Adam step.
Possible future uses are generating, editing, and merging models.
Shrinking a large model into a small one is also a possible future use.
These future uses were not tested in this paper.

## Conclusions & takeaways

Theta shows models can be learned from directly.
Theta needs no labels for its first training.
Larger Theta models usually worked better.
Six rebuilt image models averaged 55.0% accuracy with Theta-3B.
The original models averaged 77.7% accuracy.
After 10 adjustment steps, Theta-3B reached 65.3%.
Rebuilt models were still less accurate than original models.
Some models were rebuilt very poorly.
One image model stayed near 0% before adjustment.
It reached 30.6% after 10 steps with Theta-3B.
At the same computer cost, a larger Theta worked better.
Training a smaller Theta longer worked less well.
Theta was tested in detail only on small models.
Tests on models with billions of weights are still needed.
Rebuilding must become more exact.
The two times smaller form is only a modest reduction.
Modest means small in this sentence.
Theta is an early result, not a replacement for training.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| Neural network | A program that learns patterns from examples. |
| Weights | The numbers inside a neural network. |
| Training | Changing weights so a model does a task better. |
| Foundation model | A large model trained first for several later uses. |
| Token | In this paper, a group of 256 weights. |
| Encoder | A part that converts weights into a smaller form. |
| Decoder | A part that converts a smaller form back into weights. |
| Latent form | A smaller hidden list of numbers that represents a model. |
| Embedding | One list of numbers that represents a whole model. |
| Accuracy | The share of answers that are correct. |
| Adam | A standard method that updates numbers in small steps. |
| Refinement | Small adjustments that make a rebuilt model closer to the original. |
