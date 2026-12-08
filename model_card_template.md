# Model Card

For additional information see the Model Card paper: https://arxiv.org/pdf/1810.03993.pdf

## Model Details

The model used is a [Gradient Boosting Classifier](https://scikit-learn.org/1.5/modules/generated/sklearn.ensemble.GradientBoostingClassifier.html) from scikit-learn version 1.5.1. The default parameters were used; see the documentation for details.

## Intended Use

The model's purpose is to predict whether an individual's income is greater than $50,000 per year based on demographic features.

## Training Data

The training data is from a 1994 Census database known as Census Income; more information on the dataset can be found [here](https://archive.ics.uci.edu/dataset/20/census+income). The `census.csv` in the `data/` folder has only 32,561 rows compared to the 48,842 rows in the Census Income dataset it is based on; how this was trimmed is unknown.

The `census.csv` was processed by splitting the data into a train and test set of sizes 75% and 25%, respectively, using [`train_test_split`](https://scikit-learn.org/1.5/modules/generated/sklearn.model_selection.train_test_split.html) and only setting the random state parameter to 42 for reproducibility.

The data is then processed using one-hot encoding for the categorical features with [`OneHotEncoder`](https://scikit-learn.org/1.5/modules/generated/sklearn.preprocessing.OneHotEncoder.html) and a label binarizer [`LabelBinarizer`](https://scikit-learn.org/1.5/modules/generated/sklearn.preprocessing.LabelBinarizer.html) for the label on the train set.

## Evaluation Data

The evaluation data is the test set created from the 25% split of the `census.csv` mentioned in the Training Data section. 

The evaluation data is processed using the same one-hot encoder and label binarizer that were created on the training set.

## Metrics

The metrics used to evaluate the model are precision, recall, and f-beta score using scikit-learns [`precision_score`](https://scikit-learn.org/1.5/modules/generated/sklearn.metrics.precision_score.html), [`recall_score`](https://scikit-learn.org/1.5/modules/generated/sklearn.metrics.recall_score.html), and [`fbeta_score`](https://scikit-learn.org/1.5/modules/generated/sklearn.metrics.fbeta_score.html) respectively.

The models' overall scores for these metrics are:

| Precision | Recall | F-Beta |
| --------- | ------ | ------ |
| 0.8012    | 0.6212 | 0.6998 |

These metrics were also performed on each categorical feature's unique value; these scores are stored in `slice_output.txt`.

## Ethical Considerations

No bias analysis was performed on the model or data.

## Caveats and Recommendations

Some of the categorical slice scores suggest the data is skewed, and the use of setting zero division to 1 for the metrics may or may not play a factor in the extreme categorical slice scoring. These caveats were not fully explored to see the extent of their impact on the model and metric scores; these two factors and performing an ethical analysis are recommended to make the model more trustworthy.

