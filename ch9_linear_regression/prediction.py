import ast

import pandas as pd


def predict_mean(model, new_data, confidence_level=0.95):
    """Use a list for one X, or a dictionary of original column values for Multiple LR."""
    if isinstance(new_data, (dict, pd.DataFrame)):
        df = pd.DataFrame(new_data)
    else:
        names = _predictor_names(model)
        # For one variable, accept [20, 40] as well as [[20, 40]].
        if len(names) == 1 and len(new_data) > 0 and pd.api.types.is_scalar(new_data[0]):
            new_data = [new_data]
        if len(names) != len(new_data):
            raise ValueError(f"Provide one list per predictor in this order: {names}")

        if not names:
            # An intercept-only model needs one row with no explanatory variables.
            df = pd.DataFrame(index=[0])
        else:
            df = pd.DataFrame()
            for i, name in enumerate(names):
                df[name] = new_data[i]

    alpha = 1 - confidence_level
    predictions = model.get_prediction(df).summary_frame(alpha=alpha)
    return predictions[["mean", "mean_ci_lower", "mean_ci_upper"]]


def _predictor_names(model):
    """Recover original columns in formula order, including quoted column names."""
    data = model.model.data
    columns = data.frame.columns

    # statsmodels 0.15 renamed design_info to model_spec.
    if hasattr(data, "model_spec"):
        design_info = data.model_spec
    else:
        design_info = data.design_info

    predictors = []

    # A term like I(size ** 2) still uses the original column "size".
    for factor in design_info.factor_infos:
        expression = factor.name()
        if expression in columns:
            names = [expression]
        else:
            names = _columns_in_expression(expression)

        for name in names:
            if name in columns and name not in predictors:
                predictors.append(name)
    return predictors


def _columns_in_expression(expression):
    """Read names from a formula without running it, in left-to-right order."""
    positions = []
    for node in ast.walk(ast.parse(expression)):
        if isinstance(node, ast.Name):
            positions.append((node.col_offset, node.id))
        # Q("column name") is how a formula quotes a column containing spaces.
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "Q" and node.args and isinstance(node.args[0], ast.Constant):
                positions.append((node.col_offset, node.args[0].value))

    positions.sort()
    return [name for position, name in positions]
